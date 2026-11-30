#!/usr/bin/env bash
# Prepara un Ubuntu limpio: instala Docker y deja el usuario listo. Ejecutar UNA vez en el servidor.
set -euo pipefail
sudo apt-get update -y
sudo apt-get install -y ca-certificates curl
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker "$USER"
echo "Listo. Cierra la sesión SSH y vuelve a entrar para que el grupo docker tenga efecto."
