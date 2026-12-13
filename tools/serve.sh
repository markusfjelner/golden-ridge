#!/bin/sh
# Serve tools/serve on :8765 (with a local three.js copy). Run tools/mk.py first.
cd "$(dirname "$0")/serve" || exit 1
[ -d node_modules/three ] || npm i --silent --no-save three@0.160.0
exec python3 -m http.server 8765
