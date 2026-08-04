"""
Policy Registry – Governance registry for YAML policies.

Stores and resolves Policy objects that define runtime behaviour.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional, Dict, Any

import yaml

from core.registry import (
    BaseRegistry,
    RegistryInfo,
    RegistryCategory,
)

from ingestion.models.policy import (
    Policy,
    PolicyManifest,
)


class PolicyRegistry(BaseRegistry[Policy]):
    """
    Registry for policies loaded from YAML.
    """


    def __init__(
        self,
        info: Optional[RegistryInfo] = None,
    ) -> None:

        if info is None:
            info = RegistryInfo(
                name="policy",
                category=RegistryCategory.GOVERNANCE,
                version="1.0",
                owner="ingestion",
                description="Runtime policies loaded from YAML.",
            )

        super().__init__(info)


    def register_policy(
        self,
        policy: Policy,
        version: Optional[str] = None,
        replace: bool = False,
        enabled: bool = True,
    ) -> None:

        version = (
            version
            or policy.spec.version
        )

        self.register(
            name=policy.name,
            item=policy,
            version=version,
            replace=replace,
            enabled=enabled,
        )


    def resolve_policy(
        self,
        name: str,
        version: Optional[str] = None,
    ) -> Policy:

        return self.resolve(
            name,
            version,
        )


    def get_policy(
        self,
        name: str,
        version: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Retrieve policy configuration data.

        Runtime consumers use this method to access policy values.
        """

        policy = self.resolve_policy(
            name,
            version,
        )

        return policy.data


    def get_policy_data(
        self,
        name: str,
        version: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Backward-compatible alias for get_policy().
        """

        return self.get_policy(
            name,
            version,
        )


    def list_policies(
        self,
    ) -> list[str]:
        """
        Return names of registered policies.
        """

        return [
            metadata.name
            for metadata in self.list_metadata()
        ]


    def load_from_manifests(
        self,
        base_manifest: Path,
        overrides: Optional[list[Path]] = None,
    ) -> None:
        """
        Load policies from YAML manifests.

        Base manifest loads first.
        Override manifests are merged on top.
        """

        manifests = [
            base_manifest
        ]

        if overrides:
            manifests.extend(
                overrides
            )


        policies: Dict[str, Policy] = {}


        for manifest_path in manifests:

            with open(
                manifest_path,
                "r",
                encoding="utf-8",
            ) as f:

                raw_manifest = yaml.safe_load(f)


            manifest = PolicyManifest(
                **raw_manifest
            )


            for name, spec in manifest.policies.items():

                policy_path = (
                    manifest_path.parent
                    /
                    spec.file
                )


                with open(
                    policy_path,
                    "r",
                    encoding="utf-8",
                ) as f:

                    policy_data = (
                        yaml.safe_load(f)
                        or {}
                    )


                if name in policies:

                    policy_data = self._merge(
                        policies[name].data,
                        policy_data,
                    )


                policies[name] = Policy(
                    name=name,
                    spec=spec,
                    data=policy_data,
                )


        for policy in policies.values():

            self.register_policy(
                policy,
                replace=True,
            )


    def _merge(
        self,
        base: Dict[str, Any],
        override: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Recursive dictionary merge.

        Override values take precedence.
        """

        merged = dict(base)


        for key, value in override.items():

            if (
                key in merged
                and isinstance(
                    merged[key],
                    dict,
                )
                and isinstance(
                    value,
                    dict,
                )
            ):

                merged[key] = self._merge(
                    merged[key],
                    value,
                )

            else:

                merged[key] = value


        return merged
