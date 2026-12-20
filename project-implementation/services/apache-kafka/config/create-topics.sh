#!/usr/bin/env bash
set -euo pipefail

BOOTSTRAP=kafka1:9092,kafka2:9092,kafka3:9092

create_topic() {
  /opt/kafka/bin/kafka-topics.sh --bootstrap-server "$BOOTSTRAP" --create --if-not-exists \
    --topic "$1" --partitions 1 --replication-factor 3 \
    --config retention.ms="$2" --config min.insync.replicas=2
}

create_topic nws.raw 259200000
create_topic nws.events 604800000

/opt/kafka/bin/kafka-topics.sh --bootstrap-server "$BOOTSTRAP" --describe