"""
CAMEAL Expertise Registry Manager

Manages the lifecycle of human expertise records.

Responsibilities:
- Expert registration
- Profile updates
- Credential verification
- Status management
- Capability lookup
- Authority lookup
- Registry audit trail

Does NOT:
- Assign experts
- Make adjudication decisions
- Approve cases
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Optional
from uuid import uuid4


@dataclass
class ExpertRecord:

    expert_id: str

    name: str

    domains: List[str]

    competencies: Dict[str, str]

    roles: List[str]

    jurisdictions: List[str]

    institutions: List[str]

    certifications: List[str]

    status: str = "pending"

    trust_score: float = 0.0

    created_at: str = field(
        default_factory=lambda:
        datetime.now(timezone.utc).isoformat()
    )

    updated_at: str = field(
        default_factory=lambda:
        datetime.now(timezone.utc).isoformat()
    )


class RegistryManager:
    """
    Central manager for CAMEAL human expertise registry.
    """


    def __init__(self):

        self.registry: Dict[str, ExpertRecord] = {}

        self.events = []


    # -------------------------------------------------
    # Registration
    # -------------------------------------------------

    def register_expert(
        self,
        expert_data: Dict
    ) -> ExpertRecord:

        expert_id = expert_data.get(
            "expert_id",
            f"EXP-{uuid4().hex[:8]}"
        )

        expert = ExpertRecord(

            expert_id=expert_id,

            name=expert_data["name"],

            domains=expert_data.get(
                "domains",
                []
            ),

            competencies=expert_data.get(
                "competencies",
                {}
            ),

            roles=expert_data.get(
                "roles",
                []
            ),

            jurisdictions=expert_data.get(
                "jurisdictions",
                []
            ),

            institutions=expert_data.get(
                "institutions",
                []
            ),

            certifications=expert_data.get(
                "certifications",
                []
            )
        )


        self.registry[expert_id] = expert


        self._record_event(
            "EXPERT_REGISTERED",
            expert_id
        )


        return expert


    # -------------------------------------------------
    # Retrieval
    # -------------------------------------------------

    def get_expert(
        self,
        expert_id: str
    ) -> Optional[ExpertRecord]:

        return self.registry.get(
            expert_id
        )


    def list_experts(
        self,
        status: Optional[str] = None
    ) -> List[ExpertRecord]:

        experts = list(
            self.registry.values()
        )

        if status:

            experts = [
                e for e in experts
                if e.status == status
            ]

        return experts


    # -------------------------------------------------
    # Capability Search
    # -------------------------------------------------

    def find_by_domain(
        self,
        domain: str
    ) -> List[ExpertRecord]:

        return [

            expert

            for expert in self.registry.values()

            if domain in expert.domains

        ]


    def find_by_competency(
        self,
        competency: str
    ) -> List[ExpertRecord]:

        return [

            expert

            for expert in self.registry.values()

            if competency in expert.competencies

        ]


    # -------------------------------------------------
    # Updates
    # -------------------------------------------------

    def update_expert(
        self,
        expert_id: str,
        updates: Dict
    ):

        expert = self.registry.get(
            expert_id
        )

        if not expert:
            raise ValueError(
                "Expert not found"
            )


        for key, value in updates.items():

            if hasattr(
                expert,
                key
            ):
                setattr(
                    expert,
                    key,
                    value
                )


        expert.updated_at = (
            datetime.now(timezone.utc)
            .isoformat()
        )


        self._record_event(
            "EXPERT_UPDATED",
            expert_id
        )


        return expert


    # -------------------------------------------------
    # Status Management
    # -------------------------------------------------

    def activate(
        self,
        expert_id: str
    ):

        return self._change_status(
            expert_id,
            "active"
        )


    def deactivate(
        self,
        expert_id: str
    ):

        return self._change_status(
            expert_id,
            "inactive"
        )


    def _change_status(
        self,
        expert_id,
        status
    ):

        expert = self.registry.get(
            expert_id
        )

        if not expert:
            raise ValueError(
                "Expert not found"
            )

        expert.status = status

        self._record_event(
            f"STATUS_CHANGED_{status.upper()}",
            expert_id
        )

        return expert


    # -------------------------------------------------
    # Validation
    # -------------------------------------------------

    def validate_profile(
        self,
        expert_id: str
    ) -> Dict:

        expert = self.registry.get(
            expert_id
        )

        if not expert:

            return {
                "valid": False,
                "reason":
                "Expert does not exist"
            }


        missing = []


        required = [
            "name",
            "domains",
            "roles",
            "competencies"
        ]


        for field_name in required:

            if not getattr(
                expert,
                field_name
            ):

                missing.append(
                    field_name
                )


        return {

            "valid":
                len(missing) == 0,

            "missing":
                missing

        }


    # -------------------------------------------------
    # Audit
    # -------------------------------------------------

    def _record_event(
        self,
        event_type,
        expert_id
    ):

        self.events.append({

            "event_id":
                str(uuid4()),

            "event":
                event_type,

            "expert_id":
                expert_id,

            "timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat()

        })
