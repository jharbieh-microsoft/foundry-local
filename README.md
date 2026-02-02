# Foundry Local
This repository contains examples and instructions for using the Foundry Local SDK with Python, along with integration with OpenAI's SDK, Langchain, and Open WebUI.

## Install Foundry Local SDK in User Mode
```bash
pip install foundry-local-sdk --user
```

## Install the OpenAI SDK in User Mode
```bash
pip install openai --user
```

## Install the Langchain SDK in User Mode
```bash
pip install langchain[openai] --user
```

## Install HTTP requests in User Mode
```bash
pip install requests --user
```

## Install Open WebUI in User Mode
```bash
pip install open-webui --user
```

If pip fails to find a distribution, use the uvx method instead (recommended on Windows):

```powershell
$env:DATA_DIR="C:\open-webui\data"; uvx --python 3.11 open-webui@latest serve
```

Note: Open WebUI expects Python 3.11.

### Run Open WebUI
This will start server at http://localhost:8080 

```bash
open-webui serve
```

# Resources
- [Foundry Local SDK - Python](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?view=foundry-classic&tabs=windows&pivots=programming-language-python)

- [Integrate with Inference SDKs](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks?view=foundry-classic&tabs=windows&pivots=programming-language-python)

- [Build a translation app with LangChain](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-use-langchain-with-foundry-local?view=foundry-classic&pivots=programming-language-python)

- [Open WebUI](https://github.com/open-webui/open-webui)