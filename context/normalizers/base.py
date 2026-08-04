from abc import ABC, abstractmethod


class BaseNormalizer(ABC):
    """Abstract base class for all normalizers."""

    dimension = None  # Must be overridden by subclasses

    @abstractmethod
    def normalize(self, value):
        """Normalize the input value and return a result dict."""
        pass

    def result(self, original, normalized):
        """Construct the standard return dictionary."""
        return {
            "dimension": self.dimension,
            "original": original,
            "normalized": normalized,
        }

    def __repr__(self):
        return f"<{self.__class__.__name__} dimension={self.dimension}>"
