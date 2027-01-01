#!/bin/bash
# Fabrique Lumivarn-Installation.exe (Linux, avec python3 + ziglang, npm, nsis). Node et cloudflared viennent de leurs sources officielles.
set -euo pipefail; cd "$(dirname "$0")"; B=${1:-/tmp/lumi-build}; V=$(python3 -c "import json;print(json.load(open('../manifeste.json'))['version'])"); NODE=24.24.0
mkdir -p "$B"; rm -rf "$B/jeu"; mkdir "$B/jeu"
[ -f "$B/node.exe" ] || (cd "$B" && npm pack "node-win-x64@$NODE" >/dev/null && tar xzf "node-win-x64-$NODE.tgz" && mv package/bin/node.exe . && rm -rf package)
[ -f "$B/cloudflared.exe" ] || curl -fsSL -o "$B/cloudflared.exe" https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe
python3 - "$B/jeu" <<'P'
import json, os, shutil, sys
for f in ['manifeste.json', *json.load(open('../manifeste.json'))['files']]: d = os.path.join(sys.argv[1], f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile('../' + f, d)
P
python3 -m ziglang rc lanceur.rc "$B/lanceur.res"
python3 -m ziglang cc -target x86_64-windows-gnu -Os -s -municode -Wall -Wno-unused -Wl,--subsystem,windows lanceur.c "$B/lanceur.res" -o "$B/Lumivarn.exe" -lws2_32 -lshell32 -lole32 -luuid -ladvapi32 -luser32
makensis -V2 -DVERSION="$V" -DBUILD="$B" -DSORTIE="$B/Lumivarn-Installation.exe" lumivarn.nsi; ls -la "$B"/*.exe
