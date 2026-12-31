#!/bin/sh
# usage: tools/toolchain.sh   Puts the pinned Blood compiler in .tools/ and prints its folder.
# blood.lock has the version and the checksum of each platform's archive.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
value() { sed -n "s/^$1=//p" "$root/blood.lock"; }
version=$(value version)
case "$(uname -s)-$(uname -m)" in
  Darwin-arm64) platform=macos-arm64 ;;
  Linux-aarch64) platform=linux-arm64 ;;
  Linux-x86_64) platform=linux-x86_64 ;;
  *) echo "toolchain: Blood has no build for $(uname -s) on $(uname -m)" >&2; exit 1 ;;
esac
wanted=$(value "$platform")
folder="$root/.tools/blood-$version"
if [ ! -x "$folder/blood" ]; then
  mkdir -p "$root/.tools"
  tmp=$(mktemp -d "$root/.tools/download.XXXXXX")
  trap 'rm -rf "$tmp"' EXIT
  archive="blood-$version-$platform.tar.gz"
  curl -fsSL --retry 3 -o "$tmp/$archive" "https://github.com/anomalyco/blood/releases/download/v$version/$archive"
  got=$(shasum -a 256 "$tmp/$archive" | cut -d ' ' -f 1)
  if [ "$got" != "$wanted" ]; then
    echo "toolchain: the checksum of $archive is $got, blood.lock says $wanted" >&2
    exit 1
  fi
  mkdir "$tmp/out"
  tar -xzf "$tmp/$archive" -C "$tmp/out"
  # The compiler looks for its standard library beside itself, so the two stay together.
  found=$(find "$tmp/out" -type f -name blood -perm -100 | head -1)
  [ -n "$found" ] || { echo "toolchain: $archive holds no compiler" >&2; exit 1; }
  mv "$(dirname "$found")" "$folder"
fi
echo "$folder"
