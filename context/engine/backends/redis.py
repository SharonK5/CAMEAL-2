"""
Redis production cache backend.

Requires:

pip install redis
"""


import json
import redis



class RedisCache:


    def __init__(
        self,
        host="localhost",
        port=6379,
        db=0
    ):

        self.client = redis.Redis(

            host=host,

            port=port,

            db=db,

            decode_responses=True
        )



    def set(
        self,
        key,
        value,
        ttl=3600
    ):

        self.client.set(

            key,

            json.dumps(value),

            ex=ttl

        )



    def get(
        self,
        key
    ):

        value = self.client.get(key)

        if value is None:
            return None


        return json.loads(value)



    def delete(
        self,
        key
    ):

        self.client.delete(key)



    def keys(self):

        return self.client.keys(
            "context:*"
        )
