#!/usr/bin/env bash
# Lädt Tweego 2.1.1 und SugarCube 2.37.3 nach ./.werkzeuge (nicht im Repo).
set -euo pipefail
cd "$(dirname "$0")/.."
Z=.werkzeuge
[ -x "$Z/tweego/tweego" ] && { echo "$Z/tweego/tweego"; exit 0; }
mkdir -p "$Z"
case "$(uname -s)" in Darwin) OS=macos ;; *) OS=linux ;; esac
curl -sSL -o "$Z/tweego.zip" "https://github.com/tmedwards/tweego/releases/download/v2.1.1/tweego-2.1.1-$OS-x64.zip"
curl -sSL -o "$Z/sc.zip" "https://github.com/tmedwards/sugarcube-2/releases/download/v2.37.3/sugarcube-2.37.3-for-twine-2.1-local.zip"
unzip -oq "$Z/tweego.zip" -d "$Z/tweego" && chmod +x "$Z/tweego/tweego"
rm -rf "$Z/tweego/storyformats/sugarcube-2" && unzip -oq "$Z/sc.zip" -d "$Z/tweego/storyformats"
rm -f "$Z"/*.zip
echo "$Z/tweego/tweego"
