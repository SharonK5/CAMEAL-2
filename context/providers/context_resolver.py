from context.governance import GovernanceContext
from context.context_registry import ContextRegistry, ReadOnlyContextRegistry

class ContextResolver:
    def __init__(self, registry: ReadOnlyContextRegistry | ContextRegistry):
        self._registry = registry

    @property
    def registry(self):
        return self._registry

    def resolve(self, identifier: str) -> GovernanceContext:
        ctx = self._registry.get(identifier)
        if ctx is None:
            raise KeyError(f"Unknown context '{identifier}'.")
        return ctx

    def resolve_many(self, identifiers: tuple[str, ...]) -> tuple[GovernanceContext, ...]:
        return tuple(self.resolve(i) for i in identifiers)

    def exists(self, identifier: str) -> bool:
        return self._registry.contains(identifier)
