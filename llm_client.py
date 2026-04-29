import os
from dotenv import load_dotenv

load_dotenv()


def estimate_tokens(text: str) -> int:
    """A simple token estimator for logging/demo purposes."""
    if not text:
        return 0
    chinese_chars = sum(1 for char in text if "\u4e00" <= char <= "\u9fff")
    other_chars = len(text) - chinese_chars
    return max(1, int(chinese_chars * 1.1 + other_chars / 4))


class MockLLM:
    """
    Local mock LLM for demo.

    You can replace this class with your real LLM provider.
    The rest of the project will not need major changes.
    """

    def generate(self, prompt: str) -> str:
        return prompt


def get_llm():
    provider = os.getenv("LLM_PROVIDER", "mock")
    if provider == "mock":
        return MockLLM()
    return MockLLM()
