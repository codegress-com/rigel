#!/bin/sh
set -eu

if [ "$#" -ne 2 ]; then
    echo "Usage: scripts/probe-profile.sh <platform/stack> <new-app-directory>" >&2
    exit 2
fi
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
"$root/bin/rigel" init "$1" "$2"
make -C "$2" doctor
make -C "$2" install
"$root/bin/rigel" readiness --root "$2"
