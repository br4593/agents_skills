#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SYSTEMD_USER_DIR="${HOME}/.config/systemd/user"
SERVICE_NAME="codex-skill-sync.service"
TIMER_NAME="codex-skill-sync.timer"
SERVICE_PATH="${SYSTEMD_USER_DIR}/${SERVICE_NAME}"
TIMER_PATH="${SYSTEMD_USER_DIR}/${TIMER_NAME}"
SYNC_SCRIPT="${REPO_ROOT}/scripts/sync_codex_skills.sh"

mkdir -p "${SYSTEMD_USER_DIR}"

cat > "${SERVICE_PATH}" <<EOF
[Unit]
Description=Sync Codex skills from ${REPO_ROOT}

[Service]
Type=oneshot
ExecStart=${SYNC_SCRIPT}
WorkingDirectory=${REPO_ROOT}
EOF

cat > "${TIMER_PATH}" <<'EOF'
[Unit]
Description=Run Codex skill sync periodically

[Timer]
OnBootSec=2m
OnUnitActiveSec=15m
Persistent=true

[Install]
WantedBy=timers.target
EOF

systemctl --user daemon-reload
systemctl --user enable --now "${TIMER_NAME}"

printf 'Installed %s and %s\n' "${SERVICE_NAME}" "${TIMER_NAME}"
