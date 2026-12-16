#!/usr/bin/env bash
# Builds the OpenAI plugin ZIP for ChatGPT and Codex from openai/ and plugin/skills/,
# exactly as they are at a commit, with the plugin's version written into plugin.json.
# scripts/openai_package.py checks the package against OpenAI's rules before zipping.
#
#   scripts/build-openai.sh           # HEAD: check a change
#   scripts/build-openai.sh v1.0.6    # a release tag, which must name the plugin version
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

# Every host gets one version number: the Claude plugin's at this commit.
version=$(jq -r '.version // empty' "$work/plugin/.claude-plugin/plugin.json")
if [ -z "$version" ]; then
  echo "error: plugin/.claude-plugin/plugin.json has no version at $ref" >&2
  exit 1
fi
if git -C "$root" show-ref --verify --quiet "refs/tags/$ref" && [ "$ref" != "v$version" ]; then
  echo "error: tag $ref doesn't name the plugin version at its commit, $version" >&2
  exit 1
fi
if jq -e 'has("version")' "$work/openai/plugin.json" > /dev/null; then
  echo "error: openai/plugin.json has a version; the build takes it from plugin/.claude-plugin/plugin.json" >&2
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
