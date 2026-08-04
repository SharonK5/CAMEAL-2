from abc import ABC, abstractmethod


class ProvenanceContract(ABC):


    @abstractmethod
    def record_lineage(
        self,
        object_id: str,
        source: str,
        transformation: str
    ):
        pass
