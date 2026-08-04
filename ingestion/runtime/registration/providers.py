from importlib import import_module


PROVIDER_IMPORTS = {
    "default": {
        "module": "ingestion.providers.file_storage",
        "class": "FileStorageProvider",
        "required": True,
    },
    "local": {
        "module": "ingestion.providers.file_storage",
        "class": "FileStorageProvider",
        "required": True,
    },
}


def register_providers(provider_registry):
    """
    Register all providers with the registry.
    """
    for name, config in PROVIDER_IMPORTS.items():

        module_name = config["module"]
        class_name = config["class"]
        required = config["required"]

        try:

            module = import_module(
                module_name
            )

            provider_class = getattr(
                module,
                class_name,
            )

            provider_registry.register(
                name,
                provider_class,
                replace=True,
            )


        except ModuleNotFoundError as exc:

            if required:
                raise RuntimeError(
                    f"Required provider '{name}' unavailable: {exc}"
                ) from exc

            print(
                f"Skipping optional provider '{name}': {exc}"
            )


        except Exception as exc:

            raise RuntimeError(
                f"Failed loading provider '{name}': {exc}"
            ) from exc
