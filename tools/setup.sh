#!/bin/sh
# Clones the sources this port is checked against, at the pinned versions, into ignored folders.
set -eu
cd "$(dirname "$0")/.."
UPSTREAM_COMMIT=908ff8e08622523a56d7da4afe9beafde61723d7
BLOOD_VERSION=0.0.28
if [ ! -d .upstream ]; then
  git clone -q https://github.com/vercel-labs/tui .upstream
fi
git -C .upstream checkout -q "$UPSTREAM_COMMIT"
if [ "${1:-}" = "--blood" ] && [ ! -d .blood-src ]; then
  git clone -q --depth 1 -b "v$BLOOD_VERSION" https://github.com/anomalyco/blood .blood-src
fi
