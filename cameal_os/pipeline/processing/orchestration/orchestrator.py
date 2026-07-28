import sys
from pathlib import Path
from uuid import uuid4
from datetime import datetime, timezone

sys.path.append(str(Path(__file__).parent.parent))

from enforcement_engine import ENFORCER
from engines.meal_engine import MEALEngine

class CAMEALOrchestrator:
    """
    Central runtime router.
    Responsibilities:
    - constitutional validation
    - intent routing
    - execution tracking
    """

    def __init__(self):
        self.engines = {
            "MEAL": lambda: MEALEngine()
        }

    def process_query(
        self,
        query: str,
        intent: str,
        context: dict,              # <-- comma added
        confidence: float = 0.9
    ):
        execution_id = str(uuid4())

        payload = {
            "execution_id": execution_id,
            "query": query,
            "intent": intent,
            "context": context,
            "confidence": confidence   # <-- use the argument, not None
        }

        # Constitutional Gate
        violations = ENFORCER.validate(payload)

        if violations:
            return {
                "status": "REJECTED",
                "execution_id": execution_id,
                "violations": violations,
                "message": "Request failed constitutional validation."
            }

        # Intent routing
        if intent not in self.engines:
            return {
                "status": "ERROR",
                "execution_id": execution_id,
                "message": f"Unsupported intent {intent}"
            }

        engine = self.engines[intent]()
        result = engine.execute(payload)

        return {
            "status": "SUCCESS",
            "execution_id": execution_id,
            "constitutional_check": "PASSED",
            "engine": intent,
            "timestamp": datetime.now(timezone.utc).isoformat(),  # <-- fixed
            "data": result
        }


# --- Test Harness ---
if __name__ == "__main__":
    orch = CAMEALOrchestrator()

    print("--- TEST 1: Missing Context ---")
    res1 = orch.process_query(
        query="Show me drought trends.",
        intent="MEAL",
        context={"spatial": "County X"},
        confidence=0.92
    )
    print(res1)

    print("\n--- TEST 2: Full Context ---")
    res2 = orch.process_query(
        query="Monitor drought indicators for County X for 2026 under NDMA oversight.",
        intent="MEAL",
        context={
            "spatial": "County X",
            "temporal": "2026",
            "jurisdictional": "NDMA",
            "institutional": "TSM Consultants",
            "operational": "normal"
        },
        confidence=0.92
    )
    print(res2)
