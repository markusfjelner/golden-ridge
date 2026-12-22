#!/bin/sh
# Serve tools/serve on :8765. Run tools/mk.py first (it copies vendor/ too).
cd "$(dirname "$0")/serve" || exit 1
exec python3 -m http.server 8765
