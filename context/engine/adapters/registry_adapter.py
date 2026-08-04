from .base_adapter import BaseAdapter
class RegistryAdapter(BaseAdapter):

    # Registry lifecycle

    def load_registry(self):
        ...

    def reload_registry(self):
        ...

    def registry_exists(self):
        ...

    def health_check(self):
        ...

    # Discovery

    def load_manifest(self):
        ...

    def load_index(self):
        ...

    def get_version(self):
        ...

    def get_registry_metadata(self):
        ...

    # Dimensions

    def get_dimension(self, name):
        ...

    def list_dimensions(self):
        ...

    def get_core_dimensions(self):
        ...

    def get_extension_dimensions(self):
        ...

    def get_custom_dimensions(self):
        ...

    def dimension_exists(self, name):
        ...

    # Validation

    def validate_dimension(self, dimension):
        ...

    def validate_context(self, context):
        ...

    def validate_value(self, dimension, value):
        ...

    def validate_schema(self, schema):
        ...

    # Resolution

    def get_allowed_values(self, dimension):
        ...

    def get_default_value(self, dimension):
        ...

    def get_dimension_schema(self, dimension):
        ...

    def resolve_alias(self, value):
        ...

    def resolve_reference(self, identifier):
        ...

    # Utilities

    def normalize(self, value):
        ...

    def serialize(self, registry):
        ...

    def export(self):
        ...
