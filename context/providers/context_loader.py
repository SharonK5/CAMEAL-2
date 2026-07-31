from typing import Sequence
from context.governance import GovernanceContext
from .context_provider import ContextProvider

class ContextLoader:
    def __init__(self, providers: Sequence[ContextProvider]):
        self._providers = providers

    def get(self, identifier: str) -> GovernanceContext | None:
        for provider in self._providers:
            ctx = provider.get(identifier)
            if ctx is not None:
                return ctx
        return None

    def load_all(self) -> Sequence[GovernanceContext]:
        seen = set()
        result = []
        for provider in self._providers:
            for ctx in provider.load_all():
                inst = ctx.institutional
                if inst and inst.identifier not in seen:
                    seen.add(inst.identifier)
                    result.append(ctx)
        return tuple(result)
