"""
In-memory context cache backend.

Used for:
- development
- testing
- lightweight deployments
"""


from datetime import datetime, timezone



class MemoryCache:


    def __init__(self):

        self.store = {}



    def set(
        self,
        key,
        value,
        ttl=None
    ):

        self.store[key] = {

            "value": value,

            "created":
                datetime.now(
                    timezone.utc
                ),

            "ttl": ttl
        }



    def get(
        self,
        key
    ):

        item = self.store.get(key)

        if not item:
            return None


        return item["value"]



    def delete(
        self,
        key
    ):

        self.store.pop(
            key,
            None
        )



    def keys(self):

        return list(
            self.store.keys()
        )



    def clear(self):

        self.store.clear()
