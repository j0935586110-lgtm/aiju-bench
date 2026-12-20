#!/bin/bash
# AI聚沙盒實測：j-ux350f 專用。每個專案一個容器，跑完銷毀。
# 用法: ./run.sh <name> <image> <command...>   網路預設關閉
#       NET=1 ./run.sh ...  開網路（先驗證來源才用）
set -euo pipefail
NAME="${1:?name}"; IMAGE="${2:?image}"; shift 2
NET="none"; [ "${NET:-0}" = "1" ] && NET="bridge"
echo "== sandbox $NAME image=$IMAGE net=$NET mem=1g cpu=2 =="
timeout 600 docker run --rm --name "aiju-$NAME" \
  --memory=1g --memory-swap=1g --cpus=2 --pids-limit=256 \
  --network="$NET" --read-only --tmpfs /tmp:rw,size=512m \
  --cap-drop=ALL --security-opt=no-new-privileges \
  "$IMAGE" "$@"
echo "== done, container removed =="
docker system df | head -5
