from .base_adapter import BaseAdapter
"""
CAMEAL Context Engine
Asset Repository Adapter

Provides integration between the Context Engine and
the Assets Repository.

Responsibilities:
- Retrieve asset metadata
- Transform asset records into context inputs
- Submit approved context updates
- Maintain repository abstraction

The adapter does not own:
- Asset storage
- Asset lifecycle rules
- Context inference logic
"""

from typing import Dict, Any, Optional
from datetime import datetime


class AssetAdapter:
    """
    Adapter for Assets Repository integration.
    """

    def __init__(self, asset_repository=None):
        """
        Initialize adapter.

        asset_repository:
            Repository client implementing asset access.
        """

        self.asset_repository = asset_repository


    def connect(self):
        """
        Establish connection with Assets Repository.
        """

        if self.asset_repository:
            return self.asset_repository.health_check()

        return False


    def get_asset(self, asset_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve asset metadata.

        Example:
            get_asset("ERA5-temperature-dataset")
        """

        if not self.asset_repository:
            return None

        return self.asset_repository.get(asset_id)



    def get_asset_metadata(self, asset_id: str) -> Dict[str, Any]:
        """
        Retrieve normalized metadata required
        for context resolution.
        """

        asset = self.get_asset(asset_id)

        if not asset:
            return {}

        return {

            "asset_id": asset.get("id"),

            "asset_type":
                asset.get("type"),

            "name":
                asset.get("name"),

            "description":
                asset.get("description"),

            "owner":
                asset.get("owner"),

            "custodian":
                asset.get("custodian"),

            "source":
                asset.get("source"),

            "created_at":
                asset.get("created_at"),

            "updated_at":
                asset.get("updated_at"),

            "domain":
                asset.get("domain"),

        }



    def extract_context_signals(
        self,
        asset_id: str
    ) -> Dict[str, Any]:
        """
        Extract initial context signals
        from asset metadata.

        These signals are passed to:
            context.engine.extraction
        """

        metadata = self.get_asset_metadata(asset_id)

        return {

            "institutional": {

                "owner":
                    metadata.get("owner"),

                "custodian":
                    metadata.get("custodian")

            },

            "operational": {

                "asset_type":
                    metadata.get("asset_type"),

                "lifecycle":
                    metadata.get("status")

            },

            "domain":
                metadata.get("domain")

        }



    def update_context_reference(
        self,
        asset_id: str,
        context_reference: Dict[str, Any]
    ) -> bool:
        """
        Attach resolved context reference
        to an asset.

        Actual mutation should occur only after
        governance approval.
        """

        if not self.asset_repository:
            return False


        return self.asset_repository.update(
            asset_id,
            {
                "context_reference":
                    context_reference,

                "context_updated_at":
                    datetime.utcnow().isoformat()
            }
        )



    def exists(self, asset_id: str) -> bool:
        """
        Check whether asset exists.
        """

        if not self.asset_repository:
            return False

        return self.asset_repository.exists(asset_id)



    def health_check(self) -> Dict[str, Any]:
        """
        Adapter health status.
        """

        return {

            "adapter":
                "asset_adapter",

            "status":
                "available"
                if self.connect()
                else "unavailable",

            "timestamp":
                datetime.utcnow().isoformat()

        }
