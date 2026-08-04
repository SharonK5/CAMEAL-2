"""
context/registry/engine/version.py

CAMEAL Registry Version Manager

Manages:
- Registry versions
- Compatibility checks
- Registry lifecycle state
- Version metadata
- Change tracking
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, Optional


# ---------------------------------------------------------
# Exceptions
# ---------------------------------------------------------

class RegistryVersionError(Exception):
    pass


# ---------------------------------------------------------
# Version Model
# ---------------------------------------------------------


@dataclass(frozen=True)
class RegistryVersion:

    registry: str
    version: str
    schema_version: str
    created_at: str
    status: str = "active"
    checksum: Optional[str] = None

    def major(self):
        return int(self.version.split(".")[0])

    def minor(self):
        return int(self.version.split(".")[1])

    def patch(self):
        return int(self.version.split(".")[2])


# ---------------------------------------------------------
# Version Manager
# ---------------------------------------------------------


class VersionManager:
    """
    Controls registry versions.

    Example:

    spatial.yaml

    version:
        registry: spatial
        version: 1.2.0
        schema_version: 1.0
        status: active
    """

    def __init__(self, cache):

        self.cache = cache

        self.registry_versions = (
            self._load_versions()
        )


    # -----------------------------------------------------

    def _load_versions(self):

        versions = {}

        for name, registry in self.cache.items():

            metadata = registry.get(
                "version",
                {}
            )

            if isinstance(metadata, str):

                metadata = {
                    "version": metadata
                }


            versions[name] = RegistryVersion(

                registry=name,

                version=metadata.get(
                    "version",
                    "0.0.0"
                ),

                schema_version=metadata.get(
                    "schema_version",
                    "1.0"
                ),

                created_at=metadata.get(
                    "created_at",
                    datetime.now(
                        timezone.utc
                    ).isoformat()
                ),

                status=metadata.get(
                    "status",
                    "active"
                ),

                checksum=metadata.get(
                    "checksum"
                )
            )

        return versions


    # -----------------------------------------------------

    def get(self, registry_name: str):

        return self.registry_versions.get(
            registry_name
        )


    # -----------------------------------------------------

    def versions(self):

        return {

            name: version.version

            for name, version

            in self.registry_versions.items()

        }


    # -----------------------------------------------------

    def is_active(self, registry_name):

        registry = self.get(
            registry_name
        )

        if registry is None:
            return False

        return registry.status == "active"


    # -----------------------------------------------------

    def compatible(
        self,
        registry_name: str,
        required_version: str
    ):

        current = self.get(
            registry_name
        )

        if current is None:

            raise RegistryVersionError(
                f"Registry '{registry_name}' "
                "does not exist."
            )


        current_major = current.major()

        required_major = int(
            required_version.split(".")[0]
        )


        # Major version changes
        # indicate breaking changes

        return (
            current_major ==
            required_major
        )


    # -----------------------------------------------------

    def require(
        self,
        registry_name,
        minimum_version
    ):

        current = self.get(
            registry_name
        )

        if current is None:

            raise RegistryVersionError(
                "Registry unavailable"
            )


        if not self._greater_or_equal(
            current.version,
            minimum_version
        ):

            raise RegistryVersionError(

                f"{registry_name} "
                f"requires >= {minimum_version}, "
                f"found {current.version}"

            )


    # -----------------------------------------------------

    def _greater_or_equal(
        self,
        current,
        minimum
    ):

        current_parts = [
            int(x)
            for x in current.split(".")
        ]

        minimum_parts = [
            int(x)
            for x in minimum.split(".")
        ]

        return current_parts >= minimum_parts


    # -----------------------------------------------------

    def deprecated(
        self,
        registry_name
    ):

        registry = self.get(
            registry_name
        )

        if registry is None:
            return False

        return registry.status == "deprecated"


    # -----------------------------------------------------

    def snapshot(self):

        """
        Returns immutable version snapshot
        for audit and provenance.
        """

        return {

            name: {

                "version": item.version,

                "schema_version":
                    item.schema_version,

                "status":
                    item.status,

                "checksum":
                    item.checksum,

            }

            for name, item

            in self.registry_versions.items()

        }
