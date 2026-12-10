#!/usr/bin/env bash
# CraftyRust · запуск Arclight 1.20.1 (Linux/macOS)
set -euo pipefail
cd "$(dirname "$0")"

REQUIRED_JAVA=17
JAVA="${JAVA17_HOME:+$JAVA17_HOME/bin/}java"
ARCLIGHT_JAR="${ARCLIGHT_JAR:-arclight.jar}"
RAM="${RAM:-6G}"

ver=$("$JAVA" -version 2>&1 | head -1 | sed -E 's/.*version "([0-9]+).*/\1/')
if [ "$ver" != "$REQUIRED_JAVA" ]; then
  echo "Потрібна Java $REQUIRED_JAVA, знайдено: $ver. Вкажи JAVA17_HOME." >&2
  exit 1
fi

# Прапорці Aikar для G1GC (Java 17)
exec "$JAVA" -Xms"$RAM" -Xmx"$RAM" \
  -XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=200 \
  -XX:+UnlockExperimentalVMOptions -XX:+DisableExplicitGC -XX:+AlwaysPreTouch \
  -XX:G1NewSizePercent=30 -XX:G1MaxNewSizePercent=40 -XX:G1HeapRegionSize=8M \
  -XX:G1ReservePercent=20 -XX:G1HeapWastePercent=5 -XX:G1MixedGCCountTarget=4 \
  -XX:InitiatingHeapOccupancyPercent=15 -XX:G1MixedGCLiveThresholdPercent=90 \
  -XX:G1RSetUpdatingPauseTimePercent=5 -XX:SurvivorRatio=32 -XX:+PerfDisableSharedMem \
  -XX:MaxTenuringThreshold=1 -Dusing.aikars.flags=https://mcflags.emc.gs -Daikars.new.flags=true \
  -jar "$ARCLIGHT_JAR" nogui
