#!/usr/bin/env bash
# Offline checks for the shared KDE Discuss desktop launcher.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DESKTOP="${ROOT}/kde-neon-editions/common/overlays/usr/share/applications/org.kde.KDEDiscuss.desktop"

[[ -f "$DESKTOP" ]]
grep -Fxq 'Name=KDE Discuss' "$DESKTOP"
grep -Fxq 'Exec=xdg-open https://discuss.kde.org/' "$DESKTOP"
grep -Fxq 'Terminal=false' "$DESKTOP"

for edition in neon-user neon-testing neon-developer-stable neon-developer-unstable; do
  script="${ROOT}/kde-neon-editions/${edition}/scripts/build-iso.sh"
  [[ -f "$script" ]]
  bash -n "$script"
  grep -Fq 'COMMON_OVERLAY="${PROJECT_DIR}/common/overlays"' "$script"
  grep -Fq 'cp -r "${COMMON_OVERLAY}/." config/includes.chroot/' "$script"
done

echo "KDE Discuss desktop integration tests passed."
