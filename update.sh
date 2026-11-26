#!/usr/bin/env bash
# Обновление из GitHub и перезапуск. Запуск: bash update.sh
set -euo pipefail
cd "$(dirname "$0")"
git pull
.venv/bin/pip install -r requirements.txt
sudo systemctl restart dexscanner
echo "Обновлено."
