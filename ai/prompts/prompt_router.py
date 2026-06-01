from pathlib import Path


class PromptRouter:
    def __init__(self):
        self.base_path = Path(__file__).parent

    def load_prompt(self, prompt_name: str) -> str:
        prompt_file = self.base_path / f"{prompt_name}.txt"

        if not prompt_file.exists():
            return "Prompt not found"

        return prompt_file.read_text(encoding="utf-8")


prompt_router = PromptRouter()