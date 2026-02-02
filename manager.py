# This example demonstrates how to use Foundry Local Manager to manage local models

# Import FoundryLocalManager from the foundry_local package
from foundry_local import FoundryLocalManager

# By using an alias, the most suitable model will be selected
# to your end-user's device.
alias = "qwen2.5-0.5b"

# Create a FoundryLocalManager instance. This will start the Foundry.
manager = FoundryLocalManager()

# List available models in the catalog
catalog = manager.list_catalog_models()
print(f"Available models in the catalog: {catalog}")

# Print out a spacer line
print("-" * 40)

# Download and load a model
model_info = manager.download_model(alias)
model_info = manager.load_model(alias)
print(f"Model info: {model_info}")

# Print out a spacer line
print("-" * 40)

# List models in cache
local_models = manager.list_cached_models()
print(f"Models in cache: {local_models}")


# Print out a spacer line
print("-" * 40)

# List loaded models
loaded = manager.list_loaded_models()
print(f"Models running in the service: {loaded}")

# Print out a spacer line
print("-" * 40)

# Unload a model
manager.unload_model(alias)
print(f"Unloaded model with alias: {alias}")