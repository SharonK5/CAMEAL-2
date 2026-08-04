"""
RabbitMQ Connector

Adapter for AMQP message queues.
"""

from typing import Iterator, Dict, Any


class RabbitMQConnector:

    name = "rabbitmq"


    def __init__(
        self,
        host: str,
        queue: str,
        port: int = 5672,
        **kwargs,
    ):

        self.host = host
        self.port = port
        self.queue = queue
        self.options = kwargs

        self.connection = None
        self.channel = None



    def connect(self):

        try:

            import pika


            self.connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host=self.host,
                    port=self.port,
                    **self.options,
                )
            )

            self.channel = (
                self.connection.channel()
            )

            return True


        except Exception as exc:

            raise ConnectionError(
                f"RabbitMQ connection failed: {exc}"
            )



    def consume(self):

        if not self.channel:
            self.connect()


        for method, properties, body in (
            self.channel.consume(
                self.queue
            )
        ):

            yield {

                "source": self.name,

                "queue": self.queue,

                "payload": body,

                "metadata": {
                    "delivery_tag":
                        method.delivery_tag
                }

            }


    def acknowledge(
        self,
        delivery_tag,
    ):

        self.channel.basic_ack(
            delivery_tag
        )


    def health(self):

        return {

            "connector": self.name,

            "status":
                "connected"
                if self.connection
                else "disconnected"

        }


    def close(self):

        if self.connection:
            self.connection.close()
