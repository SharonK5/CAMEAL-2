"""
Kafka Connector

Adapter for Apache Kafka message streams.

Responsibilities:
- Connect to Kafka broker
- Subscribe to topics
- Consume messages
- Return raw payloads

Does NOT:
- Parse evidence
- Validate data
- Store records
"""

from typing import Iterator, Dict, Any


class KafkaConnector:
    """
    Kafka message source connector.
    """

    name = "kafka"


    def __init__(
        self,
        bootstrap_servers: str,
        topic: str,
        group_id: str | None = None,
        **kwargs,
    ):

        self.bootstrap_servers = bootstrap_servers
        self.topic = topic
        self.group_id = group_id
        self.options = kwargs

        self.consumer = None


    def connect(self):

        try:
            from kafka import KafkaConsumer

            self.consumer = KafkaConsumer(
                self.topic,
                bootstrap_servers=self.bootstrap_servers,
                group_id=self.group_id,
                **self.options,
            )

            return True

        except Exception as exc:
            raise ConnectionError(
                f"Kafka connection failed: {exc}"
            )


    def consume(
        self,
    ) -> Iterator[Dict[str, Any]]:

        if not self.consumer:
            self.connect()


        for message in self.consumer:

            yield {
                "source": self.name,
                "topic": self.topic,
                "key": message.key,
                "payload": message.value,
                "timestamp": message.timestamp,
            }


    def health(self):

        return {
            "connector": self.name,
            "status": (
                "connected"
                if self.consumer
                else "disconnected"
            ),
        }


    def close(self):

        if self.consumer:
            self.consumer.close()
