#!/usr/bin/env bash
set -euo pipefail

sudo chown hadoop:users /data
[[ "$1" == namenode ]] || exec hdfs "$1"

[[ -f /data/namenode/current/VERSION ]] \
  || hdfs namenode -format -nonInteractive \
  || hdfs namenode -bootstrapStandby -nonInteractive

hdfs zkfc -formatZK -nonInteractive || [[ $? -eq 2 ]]

hdfs zkfc &
hdfs namenode &
trap 'kill $(jobs -p); wait' TERM INT
wait -n
exit 1
