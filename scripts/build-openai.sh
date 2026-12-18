#!/usr/bin/env bash
# Builds the OpenAI plugin ZIP for ChatGPT and Codex from openai/ and plugin/skills/,
# exactly as they are at a commit, with the release's version written into plugin.json.
# scripts/openai_package.py checks the package against OpenAI's rules before zipping.
#
#   scripts/build-openai.sh           # HEAD: check a change
#   scripts/build-openai.sh v1.0.6    # a release tag (docs/openai.md, "Versions and releases")
#
# The files come from git, never the working tree, so commit a change before building it.
# Prints the ZIP's path; build/ is ignored by git.
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
ref=${1:-HEAD}
if ! commit=$(git -C "$root" rev-parse --verify --quiet "$ref^{commit}"); then
  echo "error: $ref isn't a commit" >&2
  exit 1
fi

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
git -C "$root" archive "$commit" openai plugin/skills plugin/.claude-plugin/plugin.json |
  tar -x -C "$work"

# Each version number names one release, on every host. A tag either names Claude's version
# at its commit, or a newer one for an OpenAI-only release, which ships the skills of
# Claude's version unchanged.
plugin_version=$(jq -r '.version // empty' "$work/plugin/.claude-plugin/plugin.json")
if [ -z "$plugin_version" ]; then
  echo "error: plugin/.claude-plugin/plugin.json has no version at $ref" >&2
  exit 1
fi
newer() { [ "$1" != "$2" ] && [ "$(printf '%s\n' "$1" "$2" | sort -V | tail -n 1)" = "$1" ]; }

version=$plugin_version
if git -C "$root" show-ref --verify --quiet "refs/tags/$ref"; then
  if [[ ! $ref =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
    echo "error: tag $ref isn't a release tag vX.Y.Z" >&2
    exit 1
  fi
  version=${ref#v}
  if [ "$version" != "$plugin_version" ]; then
    if ! newer "$version" "$plugin_version"; then
      echo "error: tag $ref is older than the plugin version at its commit, $plugin_version" >&2
      exit 1
    fi
    if ! git -C "$root" rev-parse --verify --quiet "refs/tags/v$plugin_version^{commit}" > /dev/null; then
      echo "error: $ref would be an OpenAI-only release of plugin $plugin_version, which has no tag v$plugin_version" >&2
      exit 1
    fi
    if ! git -C "$root" diff --quiet "v$plugin_version" "$commit" -- plugin; then
      echo "error: plugin/ changed since v$plugin_version, so $ref can't be an OpenAI-only release; raise the plugin version to $version to release it for Claude too" >&2
      exit 1
    fi
  fi
else
  # Catches, before it merges, a plugin version that an OpenAI-only release already used.
  latest=$(git -C "$root" tag -l 'v*' --merged "$commit" --sort=-v:refname | head -n 1)
  if [ -n "$latest" ]; then
    released=$(git -C "$root" show "$latest:plugin/.claude-plugin/plugin.json" | jq -r .version)
    if [ "$plugin_version" != "$released" ] && ! newer "$plugin_version" "${latest#v}"; then
      echo "error: plugin version $plugin_version has to be newer than the latest release, $latest" >&2
      exit 1
    fi
  fi
fi
if jq -e 'has("version")' "$work/openai/plugin.json" > /dev/null; then
  echo "error: openai/plugin.json has a version; the build takes it from the release tag" >&2
  exit 1
fi

package="$work/package"
mkdir "$package"
cp -R "$work/openai/." "$package/"
cp -R "$work/plugin/skills" "$package/skills"
jq --arg version "$version" '{"$schema": .["$schema"], name, version: $version} + .' \
  "$work/openai/plugin.json" > "$package/plugin.json"

zip="$root/build/openai/empwr-$version.zip"
mkdir -p "$(dirname "$zip")"
rm -f "$zip" "$zip.sha256"
python3 "$root/scripts/openai_package.py" "$package" "$zip" \
  --mtime "$(git -C "$root" show -s --format=%ct "$commit")"
(cd "$(dirname "$zip")" && shasum -a 256 "$(basename "$zip")" > "$(basename "$zip").sha256")
echo "$zip"
