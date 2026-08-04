"""
MQTT Connector

Adapter for IoT and telemetry streams.
"""

from typing import Iterator, Dict, Any
import queue


class MQTTConnector:

    name = "mqtt"


    def __init__(
        self,
        broker: str,
        topic: str,
        port: int = 1883,
        **kwargs,
    ):

        self.broker = broker
        self.topic = topic
        self.port = port
        self.options = kwargs

        self.client = None
        self.messages = queue.Queue()



    def connect(self):

        try:

            import paho.mqtt.client as mqtt


            self.client = mqtt.Client()


            self.client.connect(
                self.broker,
                self.port
            )


            self.client.subscribe(
                self.topic
            )


            return True


        except Exception as exc:

            raise ConnectionError(
                f"MQTT connection failed: {exc}"
            )



    def consume(self):

        if not self.client:
            self.connect()


        while True:

            message = (
                self.messages.get()
            )


            yield {

                "source": self.name,

                "topic": self.topic,

                "payload": message

            }



    def health(self):

        return {

            "connector": self.name,

            "status":
                "connected"
                if self.client
                else "disconnected"

        }



    def close(self):

        if self.client:
            self.client.disconnect()
