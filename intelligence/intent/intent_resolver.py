"""
Intent Resolution.

Selects best intent when multiple candidates exist.
"""


class IntentResolver:


    def resolve(
        self,
        candidates: list,
    ):

        if not candidates:

            return None


        return max(
            candidates,
            key=lambda x:
            x.get(
                "confidence",
                0
            )
        )
