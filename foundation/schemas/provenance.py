"""
CAMEAL Provenance Schema

Defines the immutable lineage record for
data, evidence, knowledge, decisions,
and AI-generated outputs.

Used by:
- Ingestion Service
- Evidence Repository
- Knowledge Repository
- RAG Pipeline
- Audit Layer
- Governance Layer
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional
from uuid import uuid4


class ProvenanceType(Enum):
    """
    Origin classification.
    """

    SOURCE = "source"

    DERIVED = "derived"

    TRANSFORMED = "transformed"

    GENERATED = "generated"

    HUMAN_REVIEWED = "human_reviewed"

    APPROVED = "approved"



class ActorType(Enum):
    """
    Entity responsible for an action.
    """

    HUMAN = "human"

    AI_MODEL = "ai_model"

    SYSTEM = "system"

    EXTERNAL_SOURCE = "external_source"



class TransformationType(Enum):
    """
    Processing operation applied.
    """

    INGESTION = "ingestion"

    CLEANING = "cleaning"

    NORMALIZATION = "normalization"

    EXTRACTION = "extraction"

    CLASSIFICATION = "classification"

    EMBEDDING = "embedding"

    RETRIEVAL = "retrieval"

    SYNTHESIS = "synthesis"

    REVIEW = "review"



@dataclass
class ProvenanceActor:
    """
    Represents who or what performed an action.
    """

    actor_id: str

    actor_type: ActorType

    name: Optional[str] = None

    version: Optional[str] = None



@dataclass
class TransformationRecord:
    """
    Records a processing step.
    """

    transformation_type: TransformationType

    actor: ProvenanceActor

    description: str

    timestamp: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )

    parameters: Dict[str, Any] = field(
        default_factory=dict
    )

    input_hash: Optional[str] = None

    output_hash: Optional[str] = None



@dataclass
class ProvenanceRecord:
    """
    Complete lineage record.
    """

    provenance_id: str = field(
        default_factory=lambda:
        f"PROV-{uuid4().hex[:12]}"
    )

    object_id: str = ""

    object_type: str = ""

    provenance_type: ProvenanceType = (
        ProvenanceType.SOURCE
    )

    source_uri: Optional[str] = None

    source_name: Optional[str] = None

    source_version: Optional[str] = None

    parent_ids: List[str] = field(
        default_factory=list
    )

    transformations: List[
        TransformationRecord
    ] = field(
        default_factory=list
    )

    context_reference: Dict[str, Any] = field(
        default_factory=dict
    )

    integrity_hash: Optional[str] = None

    created_at: datetime = field(
        default_factory=lambda:
        datetime.now(timezone.utc)
    )


    def add_transformation(
        self,
        transformation: TransformationRecord
    ) -> None:
        """
        Append a lineage event.
        """

        self.transformations.append(
            transformation
        )


    def add_parent(
        self,
        parent_id: str
    ) -> None:
        """
        Link derived objects to sources.
        """

        if parent_id not in self.parent_ids:
            self.parent_ids.append(
                parent_id
            )


    def validate(self) -> None:
        """
        Validate provenance integrity.
        """

        if not self.object_id:
            raise ValueError(
                "object_id is required."
            )

        if not self.object_type:
            raise ValueError(
                "object_type is required."
            )


        if (
            self.provenance_type
            == ProvenanceType.SOURCE
            and not self.source_uri
        ):
            raise ValueError(
                "Source provenance requires source_uri."
            )


    def lineage_depth(self) -> int:
        """
        Estimate lineage complexity.
        """

        return len(
            self.parent_ids
        )


    def to_dict(self) -> Dict[str, Any]:
        """
        Serialize provenance.
        """

        return {

            "provenance_id":
                self.provenance_id,

            "object_id":
                self.object_id,

            "object_type":
                self.object_type,

            "provenance_type":
                self.provenance_type.value,

            "source_uri":
                self.source_uri,

            "source_name":
                self.source_name,

            "source_version":
                self.source_version,

            "parent_ids":
                self.parent_ids,

            "transformations":
                [
                    {
                        "type":
                            t.transformation_type.value,

                        "actor":
                            t.actor.actor_id,

                        "description":
                            t.description,

                        "timestamp":
                            t.timestamp.isoformat()
                    }
                    for t in self.transformations
                ],

            "context_reference":
                self.context_reference,

            "integrity_hash":
                self.integrity_hash,

            "created_at":
                self.created_at.isoformat()
        }
