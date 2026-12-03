#!/usr/bin/env bash
# claude plugin eval only reads evals/ from inside the plugin folder, and evals/ can't
# ship in plugin/, so run against a copy with evals/ linked in.
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
build="$root/build/empwr"

rm -rf "$build"
mkdir -p "$build"
cp -R "$root/plugin/." "$build/"
ln -s "$root/evals" "$build/evals"

exec claude plugin eval "$build" "$@"
