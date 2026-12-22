#!/bin/bash
# Build Deliverables.zip after the recording:  bash scripts/make_deliverables.sh
#   input 1/            the repo as committed (starting workflow)
#   final output 1/     the same repo with the workflow as saved in Orange
#   final output 2.csv  all changes with expected gain and decision, saved from Orange
set -euo pipefail
cd "$(dirname "$0")/.."
OWS="Self-changes.ows"; CSV="final output 2.csv"
OUT="${OUT:-$HOME/Documents/Deliverables.zip}"; OLD="$(dirname "$OUT")/Deliverables-old"
[ -f "$CSV" ] || { echo "Missing '$CSV'. Click 'Save decisions' in Orange first."; exit 1; }
if git diff --quiet HEAD -- "$OWS"; then echo "'$OWS' is unchanged. Use File > Save in Orange first."; exit 1; fi
WORK="$(mktemp -d)"; trap 'rm -rf "$WORK"' EXIT
D="$WORK/Deliverables"; mkdir -p "$D/input 1" "$D/final output 1"
git archive HEAD | tar -x -C "$D/input 1"
git archive HEAD | tar -x -C "$D/final output 1"
cp -p "$OWS" "$D/final output 1/"; cp -p "$CSV" "$D/"
if [ -f "$OUT" ]; then mkdir -p "$OLD"; mv "$OUT" "$OLD/Deliverables-$(date +%Y%m%d-%H%M%S).zip"; fi
(cd "$WORK" && COPYFILE_DISABLE=1 zip -qrX "$OUT" Deliverables)
echo "wrote $OUT"; unzip -l "$OUT"
