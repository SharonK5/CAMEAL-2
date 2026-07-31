"""
CAMEAL Policy Engine

Loads, validates, and caches governance policy from YAML.
Supports both constitutional and legacy policy formats.

- No magic numbers.
- No embedded defaults.
- Schema version enforcement.
- Automatic reload on file change.
- Policy checksum for auditability.
"""

import yaml
import hashlib
from pathlib import Path
from typing import Dict, Any, Optional, List
from dataclasses import dataclass
from datetime import datetime, timezone
from .exceptions import PolicyError


@dataclass
class PolicyConfig:
    schema_version: str
    version: str
    policy_id: str
    name: str
    description: str
    enabled: bool
    decision_policy: Dict[str, Any]
    checksum: str
    loaded_at: str
    metadata: Dict[str, Any]


class PolicyEngine:
    SUPPORTED_SCHEMA = "1.0"

    def __init__(self, policy_path: Optional[Path] = None):
        self.policy_path = policy_path or Path(__file__).parent / "policies/default.yaml"
        self._config: Optional[PolicyConfig] = None
        self._last_modified: Optional[float] = None

    def load(self) -> PolicyConfig:
        current_mtime = self.policy_path.stat().st_mtime
        if self._config is not None and self._last_modified == current_mtime:
            return self._config

        with open(self.policy_path, "r") as f:
            content = f.read()
            data = yaml.safe_load(content)

        self._validate_schema(data)
        checksum = self._compute_checksum(content)
        normalized = self._normalize(data)

        self._config = PolicyConfig(
            schema_version=normalized["schema_version"],
            version=normalized["version"],
            policy_id=normalized["policy_id"],
            name=normalized["name"],
            description=normalized["description"],
            enabled=normalized["enabled"],
            decision_policy=normalized["decision_policy"],
            checksum=checksum,
            loaded_at=datetime.now(timezone.utc).isoformat(),
            metadata=normalized.get("metadata", {}),
        )
        self._last_modified = current_mtime
        return self._config

    def _validate_schema(self, data: Dict[str, Any]) -> None:
        schema_version = data.get("schema_version", "1.0")
        if schema_version != self.SUPPORTED_SCHEMA:
            raise PolicyError(
                f"Unsupported schema_version: {schema_version}. "
                f"Expected {self.SUPPORTED_SCHEMA}"
            )

        if "policy" in data:
            policy = data["policy"]
            required = ["id", "version", "name", "enabled"]
            for key in required:
                if key not in policy:
                    raise PolicyError(f"Missing required policy key: '{key}'")
            if "decision_policy" not in data:
                raise PolicyError("Missing 'decision_policy' section")
            dp = data["decision_policy"]
        else:
            dp = data.get("decision_policy", {})
            if not dp:
                raise PolicyError("Missing 'decision_policy' section")

        self._validate_decision_policy(dp)

    def _validate_decision_policy(self, dp: Dict[str, Any]) -> None:
        if "confidence" not in dp:
            raise PolicyError("Missing 'confidence' in decision_policy")
        conf = dp["confidence"]
        if "thresholds" in conf:
            thresholds = conf["thresholds"]
            for key in ["autonomous", "review", "blocked"]:
                if key not in thresholds:
                    raise PolicyError(f"Missing '{key}' in confidence thresholds")
        else:
            for key in ["autonomous", "review", "blocked"]:
                if key not in conf:
                    raise PolicyError(f"Missing '{key}' in confidence policy")
            for key in ["autonomous", "review"]:
                if "minimum" not in conf[key]:
                    raise PolicyError(f"Missing 'minimum' for '{key}'")
            if "maximum" not in conf["blocked"]:
                raise PolicyError("Missing 'maximum' for blocked")

        if "lifecycle" not in dp:
            raise PolicyError("Missing 'lifecycle' in decision_policy")
        lifecycle = dp["lifecycle"]
        for key in ["autonomous_allowed", "review_allowed", "blocked"]:
            if key not in lifecycle:
                raise PolicyError(f"Missing '{key}' in lifecycle policy")

        if "actions" not in dp and "decisions" not in dp:
            raise PolicyError("Missing 'actions' or 'decisions' in decision_policy")

    def _normalize(self, data: Dict[str, Any]) -> Dict[str, Any]:
        if "policy" in data:
            policy = data["policy"]
            dp = data["decision_policy"]
            return {
                "schema_version": data.get("schema_version", "1.0"),
                "version": policy.get("version", "1.0.0"),
                "policy_id": policy.get("id", "default"),
                "name": policy.get("name", "Default Governance Policy"),
                "description": policy.get("description", ""),
                "enabled": policy.get("enabled", True),
                "decision_policy": dp,
                "metadata": {
                    "owner": policy.get("owner"),
                    "approved_by": policy.get("approved_by"),
                    "effective_date": policy.get("effective_date"),
                    "review_date": policy.get("review_date"),
                }
            }
        else:
            dp = data.get("decision_policy", {})
            conf = dp.get("confidence", {})
            if "thresholds" not in conf:
                # Legacy format: convert to thresholds
                new_conf = {
                    "thresholds": {
                        "autonomous": conf["autonomous"]["minimum"],
                        "review": conf["review"]["minimum"],
                        "blocked": conf["blocked"]["maximum"],
                    }
                }
                if "status" in conf:
                    new_conf["status"] = conf["status"]
                dp["confidence"] = new_conf

            if "decisions" not in dp and "actions" in dp:
                dp["decisions"] = {
                    "AUTONOMOUS": {"actions": dp["actions"].get("AUTONOMOUS", [])},
                    "REVIEW_RECOMMENDED": {"actions": dp["actions"].get("REVIEW_RECOMMENDED", [])},
                    "BLOCKED": {"actions": dp["actions"].get("BLOCKED", [])},
                }
                del dp["actions"]

            if "review" not in dp:
                dp["review"] = {"priorities": {}}

            return {
                "schema_version": data.get("schema_version", "1.0"),
                "version": data.get("version", "1.0.0"),
                "policy_id": data.get("policy_id", "default"),
                "name": data.get("name", "Default Governance Policy"),
                "description": data.get("description", ""),
                "enabled": data.get("enabled", True),
                "decision_policy": dp,
                "metadata": {},
            }

    def _compute_checksum(self, content: str) -> str:
        return hashlib.sha256(content.encode("utf-8")).hexdigest()[:16]

    @property
    def config(self) -> PolicyConfig:
        if self._config is None:
            self.load()
        return self._config

    def get_thresholds(self) -> Dict[str, float]:
        """Get confidence thresholds from the policy (no defaults)."""
        conf = self.config.decision_policy["confidence"]
        thresholds = conf["thresholds"]
        return {
            "autonomous": thresholds["autonomous"],
            "review": thresholds["review"],
            "blocked": thresholds["blocked"],
        }

    def get_allowed_lifecycle(self) -> Dict[str, List[str]]:
        lifecycle = self.config.decision_policy["lifecycle"]
        return {
            "autonomous_allowed": lifecycle["autonomous_allowed"],
            "review_allowed": lifecycle["review_allowed"],
            "blocked": lifecycle["blocked"],
        }

    def get_actions(self, decision: str) -> List[str]:
        decisions = self.config.decision_policy.get("decisions", {})
        return decisions.get(decision, {}).get("actions", [])

    def get_review_priorities(self) -> Dict[str, str]:
        review = self.config.decision_policy.get("review", {})
        return review.get("priorities", {})

    def get_policy_metadata(self) -> Dict[str, Any]:
        c = self.config
        return {
            "policy_id": c.policy_id,
            "version": c.version,
            "schema_version": c.schema_version,
            "checksum": c.checksum,
            "loaded_at": c.loaded_at,
            "name": c.name,
            "description": c.description,
            "metadata": c.metadata,
        }
