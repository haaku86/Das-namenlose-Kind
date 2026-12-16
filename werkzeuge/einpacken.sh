#!/usr/bin/env bash
# Twee-Text -> Twine-Datei, Passagen in der Story-Karte als Ablaufplan anordnen.
set -euo pipefail
cd "$(dirname "$0")/.."
T=$(werkzeuge/tweego-holen.sh)
python3 werkzeuge/anordnen.py .werkzeuge/story.twee
"$T" -o "prototyp/Das namenlose Kind.html" .werkzeuge/story.twee
echo "prototyp/Das namenlose Kind.html"
