# This example demonstrates how to initialize Foundry Local Manager with a specific model alias

# Import FoundryLocalManager from the foundry_local package
from foundry_local import FoundryLocalManager

# Define the model alias to use
alias = "qwen2.5-0.5b"

# Initialize and optionally bootstrap with a model
manager = FoundryLocalManager(alias_or_model_id=alias, bootstrap=True)

# Print out a spacer line
print("-" * 40)