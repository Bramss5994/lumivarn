#!/bin/bash
# Installe un monde Lumivarn ouvert 24 h/24 sur un serveur loué (Debian 12+ ou Ubuntu 22.04+). À lancer en root.
set -euo pipefail; [ "$(id -u)" = 0 ] || { echo "Lance cette commande en root (sudo)."; exit 1; }
apt-get update -qq; apt-get install -y -qq curl git ca-certificates xz-utils >/dev/null; A=$(uname -m); case $A in x86_64) A=x64;; aarch64) A=arm64;; *) echo "Processeur non géré : $A"; exit 1;; esac
V=$(curl -fsSL https://nodejs.org/dist/latest-v24.x/SHASUMS256.txt | grep "linux-$A.tar.xz"); F=${V##* }; cd /tmp; curl -fsSLO "https://nodejs.org/dist/latest-v24.x/$F"; echo "$V" | sha256sum -c - >/dev/null; mkdir -p /opt/lumivarn/moteur; tar xJf "$F" -C /opt/lumivarn/moteur --strip-components=1; rm "$F"
[ -d /opt/lumivarn/source ] && git -c safe.directory=/opt/lumivarn/source -C /opt/lumivarn/source pull -q || git clone -q --depth 1 https://github.com/Bramss5994/lumivarn /opt/lumivarn/source
id lumivarn >/dev/null 2>&1 || useradd --system --home /opt/lumivarn --shell /usr/sbin/nologin lumivarn; chown -R lumivarn: /opt/lumivarn
cat > /etc/systemd/system/lumivarn.service <<S
[Unit]
Description=Lumivarn
After=network-online.target
Wants=network-online.target
[Service]
User=lumivarn
Environment=LUMI_INST=/opt/lumivarn PORT=7777
ExecStart=/opt/lumivarn/moteur/bin/node /opt/lumivarn/source/serveur/veille.mjs
Restart=always
NoNewPrivileges=yes
ProtectSystem=strict
ReadWritePaths=/opt/lumivarn
ProtectHome=yes
PrivateTmp=yes
[Install]
WantedBy=multi-user.target
S
systemctl daemon-reload; systemctl enable -q --now lumivarn; systemctl restart lumivarn; command -v ufw >/dev/null && ufw status | grep -q "Status: active" && ufw allow 7777/tcp >/dev/null
for i in $(seq 1 30); do [ -f /opt/lumivarn/sauvegarde/monde2.json ] && break; sleep 1; done; C=$(/opt/lumivarn/moteur/bin/node -p "JSON.parse(fs.readFileSync('/opt/lumivarn/sauvegarde/monde2.json')).code"); IP=$(curl -4fsS https://api.ipify.org)
echo; echo "  Ton monde est ouvert jour et nuit. Lien à garder et à envoyer à tes amis :"; echo; echo "  http://$IP:7777/?code=$C"; echo
