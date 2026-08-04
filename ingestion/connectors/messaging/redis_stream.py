"""
Redis Streams Connector
"""

from typing import Iterator, Dict, Any


class RedisStreamConnector:

    name = "redis_stream"


    def __init__(
        self,
        host: str,
        stream: str,
        group: str | None = None,
        port: int = 6379,
        **kwargs,
    ):

        self.host = host
        self.port = port
        self.stream = stream
        self.group = group
        self.options = kwargs

        self.client = None



    def connect(self):

        try:

            import redis


            self.client = redis.Redis(
                host=self.host,
                port=self.port,
                **self.options,
            )


            return True


        except Exception as exc:

            raise ConnectionError(
                f"Redis connection failed: {exc}"
            )



    def consume(self):

        if not self.client:
            self.connect()


        while True:

            messages = (
                self.client.xread(
                    {
                        self.stream:
                        "$"
                    },
                    block=0,
                )
            )


            for stream, items in messages:

                for message_id, data in items:

                    yield {

                        "source": self.name,

                        "stream": stream,

                        "id": message_id,

                        "payload": data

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
            self.client.close()
