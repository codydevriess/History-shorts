#!/bin/bash
# Replaces branch `media` with only the given videos, so the repository stays small.
set -e
cd "$(dirname "$0")"; U=$(git remote get-url origin); T=$(mktemp -d); H=$PWD
for n in "$@"; do cp "videos/$n.mp4" "$T/"; done
cd "$T"; git init -q -b media; git add .; git -c user.name="$(git -C "$H" log -1 --format=%an)" -c user.email="$(git -C "$H" log -1 --format=%ae)" commit -qm "Newest videos"
git push -qf "$U" media
for n in "$@"; do L="https://raw.githubusercontent.com/codydevriess/History-shorts/media/$n.mp4"; for i in 1 2 3 4 5 6; do curl -sfIL "$L" >/dev/null && break; sleep 10; done; curl -sIL -o /dev/null -w "%{http_code} $L\n" "$L"; done
