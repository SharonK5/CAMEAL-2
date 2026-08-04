from .base_adapter import BaseAdapter

class CatalogAdapter(BaseAdapter):

    # ----------------------------------------------------
    # Connection
    # ----------------------------------------------------

    def connect(self):
        """Connect to the Catalog Repository."""

    def disconnect(self):
        """Close repository connection."""

    def health_check(self):
        """Repository health."""

    # ----------------------------------------------------
    # Catalogs
    # ----------------------------------------------------

    def list_catalogs(self):
        """Return all catalogs."""

    def get_catalog(self, catalog_id):
        """Retrieve a catalog."""

    def find_catalog(self, **filters):
        """Search catalogs."""

    # ----------------------------------------------------
    # Assets
    # ----------------------------------------------------

    def list_assets(self, catalog):

        """List catalog assets."""

    def get_asset(self, asset_id):

        """Retrieve an asset."""

    def search_assets(self, query):

        """Search assets."""

    # ----------------------------------------------------
    # Metadata
    # ----------------------------------------------------

    def get_metadata(self, asset_id):

        """Asset metadata."""

    def get_manifest(self):

        """Catalog manifest."""

    def get_schema(self, schema_name):

        """Validation schema."""

    def get_index(self):

        """Master catalog index."""

    # ----------------------------------------------------
    # Context
    # ----------------------------------------------------

    def get_context_mapping(self, asset_type):

        """Context mapping."""

    def get_domain_mapping(self, asset_type):

        """Domain mapping."""

    def get_ontology_mapping(self, asset_type):

        """Ontology mapping."""

    # ----------------------------------------------------
    # Validation
    # ----------------------------------------------------

    def validate_catalog(self, catalog):

        """Validate catalog."""

    def validate_asset(self, asset):

        """Validate asset."""

    # ----------------------------------------------------
    # Transformation
    # ----------------------------------------------------

    def to_context_object(self, asset):

        """Convert asset to Context Engine format."""

    def normalize(self, asset):

        """Normalize metadata."""
