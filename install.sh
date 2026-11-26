#!/usr/bin/env bash
# Установка DEX Scanner как службы systemd (Ubuntu). Запуск: bash install.sh
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$DIR"

echo "==> Установка пакетов"
sudo apt-get update -y
sudo apt-get install -y python3 python3-venv python3-pip git

echo "==> Виртуальное окружение"
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements.txt

if [ ! -f .env ]; then
  echo "==> Настройка .env (ввод токена скрыт)"
  read -r -s -p "BOT_TOKEN: " BOT_TOKEN; echo
  read -r -p "OWNER_ID (твой числовой Telegram ID): " OWNER_ID
  umask 077
  cat > .env <<EOT
BOT_TOKEN=$BOT_TOKEN
OWNER_ID=$OWNER_ID
DATABASE_URL=sqlite+aiosqlite:///data/scanner.db
EOT
  chmod 600 .env
fi

echo "==> Служба systemd"
sudo tee /etc/systemd/system/dexscanner.service >/dev/null <<EOT
[Unit]
Description=DEX Scanner V2 Telegram bot
After=network-online.target
Wants=network-online.target

[Service]
User=$USER
WorkingDirectory=$DIR
ExecStart=$DIR/.venv/bin/python main.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
EOT

sudo systemctl daemon-reload
sudo systemctl enable --now dexscanner
sleep 3
sudo systemctl --no-pager status dexscanner | head -n 12

echo
echo "Готово. Напиши боту /start в Telegram."
echo "Логи:      sudo journalctl -u dexscanner -f"
echo "Перезапуск: sudo systemctl restart dexscanner"
