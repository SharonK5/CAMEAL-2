"""
CAMEAL HITL Audit Logger

Records immutable governance events.

Responsibilities:
- Capture adjudication lifecycle events
- Record actor actions
- Preserve timestamps
- Maintain event integrity
- Support audit queries

Does NOT:
- Make decisions
- Validate evidence
- Modify outcomes
"""

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Dict, List, Any, Optional
import hashlib
import json
import uuid



@dataclass(frozen=True)
class AuditEvent:

    event_id: str

    case_id: str

    event_type: str

    actor_id: Optional[str]

    component: str

    details: Dict[str, Any]

    timestamp: str

    integrity_hash: str



class AuditLogger:
    """
    Immutable event audit recorder.
    """


    def __init__(self):

        self._events: List[AuditEvent] = []



    def record(
        self,
        case_id: str,
        event,
        actor_id: Optional[str] = None,
        component: str = "HITL"
    ) -> AuditEvent:


        if isinstance(event, str):

            event_type = event

            details = {}


        elif isinstance(event, dict):

            event_type = event.get(
                "action",
                "UNKNOWN"
            )

            details = event


        else:

            raise TypeError(
                "Event must be string or dictionary"
            )


        timestamp = (
            datetime.now(
                timezone.utc
            )
            .isoformat()
        )


        payload = {

            "case_id":
                case_id,

            "event_type":
                event_type,

            "actor_id":
                actor_id,

            "component":
                component,

            "details":
                details,

            "timestamp":
                timestamp
        }


        integrity_hash = (
            self._hash(payload)
        )


        audit_event = AuditEvent(

            event_id=
                str(uuid.uuid4()),

            case_id=
                case_id,

            event_type=
                event_type,

            actor_id=
                actor_id,

            component=
                component,

            details=
                details,

            timestamp=
                timestamp,

            integrity_hash=
                integrity_hash
        )


        self._events.append(
            audit_event
        )


        return audit_event



    def get_case_history(
        self,
        case_id: str
    ) -> List[AuditEvent]:


        return [

            event

            for event
            in self._events

            if event.case_id == case_id
        ]



    def get_events(
        self,
        event_type: Optional[str] = None
    ) -> List[AuditEvent]:


        if event_type is None:

            return self._events.copy()


        return [

            event

            for event
            in self._events

            if event.event_type == event_type
        ]



    def verify_event(
        self,
        event_id: str
    ) -> bool:


        event = next(
            (
                e
                for e
                in self._events
                if e.event_id == event_id
            ),
            None
        )


        if not event:

            return False


        payload = {

            "case_id":
                event.case_id,

            "event_type":
                event.event_type,

            "actor_id":
                event.actor_id,

            "component":
                event.component,

            "details":
                event.details,

            "timestamp":
                event.timestamp
        }


        return (
            self._hash(payload)
            ==
            event.integrity_hash
        )



    def export_case_audit(
        self,
        case_id: str
    ) -> List[Dict[str, Any]]:


        return [

            asdict(event)

            for event
            in self.get_case_history(
                case_id
            )
        ]



    def _hash(
        self,
        payload: Dict[str, Any]
    ) -> str:


        serialized = json.dumps(
            payload,
            sort_keys=True
        )


        return hashlib.sha256(
            serialized.encode()
        ).hexdigest()
