#!/usr/bin/env bash
# claude plugin eval only reads evals/ from inside the plugin folder (and refuses a
# symlink there), and evals/ can't ship in plugin/, so run against a copy.
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
build="$root/build/empwr"

rm -rf "$build"
mkdir -p "$build"
cp -R "$root/plugin/." "$build/"
cp -R "$root/evals" "$build/evals"
rm -rf "$build/evals/results"

status=0
claude plugin eval "$build" "$@" || status=$?

if [ -d "$build/evals/results" ]; then
  mkdir -p "$root/evals/results"
  cp -R "$build/evals/results/." "$root/evals/results/"
fi
exit "$status"
