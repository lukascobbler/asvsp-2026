import json
import logging
import os
import signal
import threading
from datetime import datetime, timezone

from confluent_kafka import Producer

BOOTSTRAP_SERVERS = os.environ["KAFKA_BOOTSTRAP_SERVERS"]
TOPIC = os.environ["KAFKA_TOPIC"]
POLL_INTERVAL_SECONDS = float(os.environ["POLL_INTERVAL_SECONDS"])

logging.basicConfig(
    level=os.environ.get("LOG_LEVEL", "WARNING"),
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
log = logging.getLogger("nws-poller")
stop = threading.Event()


def poll_source():
    # todo send each message of the json as a separate message
    return {"key": "1", "value": "something"}


def on_delivery(error, message):
    if error is not None:
        log.error("Delivery to %s failed: %s", message.topic(), error)


def publish(producer, payload):
    record = {
        "polled_at": datetime.now(timezone.utc).isoformat(),
        "payload": payload,
    }
    producer.produce(TOPIC, key=payload["key"], value=json.dumps(record).encode("utf-8"), on_delivery=on_delivery)
    producer.poll(0)


def main():
    signal.signal(signal.SIGTERM, lambda *_: stop.set())
    signal.signal(signal.SIGINT, lambda *_: stop.set())

    producer = Producer({
        "bootstrap.servers": BOOTSTRAP_SERVERS,
        "client.id": "nws-poller",
        "acks": "all",
        "enable.idempotence": True,
        "compression.type": "zstd",
    })

    while not stop.is_set():
        try:
            publish(producer, poll_source())
        except Exception:
            log.exception("Polling failed")
        stop.wait(POLL_INTERVAL_SECONDS)

    producer.flush(30)


if __name__ == "__main__":
    main()