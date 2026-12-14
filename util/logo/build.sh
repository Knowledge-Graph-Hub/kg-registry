#!/usr/bin/env bash
# Rebuild the animated home-page logo (_includes/network-logo.svg) from the svgoat
# sources in this directory. Needs a Rust toolchain; the site build itself does not.
#
#   util/logo/build.sh [path/to/svgoat/checkout]
#
# Without an argument, svgoat is cloned into a temporary directory at the pinned commit.
set -euo pipefail

SVGOAT_REPO=https://github.com/LucaCappelletti94/svgoat
SVGOAT_COMMIT=bb53911  # svgoat is young and changing quickly; bump this deliberately.

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
target="$here/../../_includes/network-logo.svg"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

if [[ $# -ge 1 ]]; then
    svgoat_dir="$(cd "$1" && pwd)"
else
    svgoat_dir="$work/svgoat"
    git clone --quiet "$SVGOAT_REPO" "$svgoat_dir"
    git -C "$svgoat_dir" checkout --quiet "$SVGOAT_COMMIT"
fi

cargo build --quiet --release --manifest-path "$svgoat_dir/Cargo.toml" -p svgoat-cli
svgoat="$svgoat_dir/target/release/svgoat"

"$svgoat" check "$here/project.toml"
"$svgoat" build "$here/project.toml" "$work/out" >/dev/null
cp "$work/out/scenes/kglogo.svg" "$target"
echo "Wrote $target ($(wc -c <"$target") bytes)"
