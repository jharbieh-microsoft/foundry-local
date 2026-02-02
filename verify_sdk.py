# This example demonstrates how to verify the Foundry Local SDK installation

# Import FoundryLocalManager from the foundry_local package
from foundry_local import FoundryLocalManager

manager = FoundryLocalManager()
manager.start_service()

catalog = manager.list_catalog_models()
print(f"Catalog models available: {len(catalog)}")