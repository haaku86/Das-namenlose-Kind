#!/usr/bin/env bash
# Twine-Datei -> lesbarer Twee-Text (zum Bearbeiten). Ergebnis: .werkzeuge/story.twee
set -euo pipefail
cd "$(dirname "$0")/.."
T=$(werkzeuge/tweego-holen.sh)
"$T" -d "prototyp/Das namenlose Kind.html" -o .werkzeuge/story.twee
echo ".werkzeuge/story.twee"
