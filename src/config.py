from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT_DIR / "output"
EXAMPLES_DIR = ROOT_DIR / "examples"

OUTPUT_DIR.mkdir(exist_ok=True)

DEFAULT_MODEL = "gpt-4o-mini"

LLM_PROVIDERS = {
    "openai": {
        "base_url": None,
    },
    "dashscope": {
        "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
    },
}
