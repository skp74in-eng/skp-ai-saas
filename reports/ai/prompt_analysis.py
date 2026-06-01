from datetime import datetime
from collections import Counter
from typing import List, Dict, Any


class PromptAnalysis:
    """
    Enterprise Prompt Intelligence Engine
    """

    def __init__(self, prompts: List[Dict[str, Any]]):
        self.prompts = prompts

    def generate(self) -> Dict[str, Any]:

        total_prompts = len(self.prompts)

        prompt_lengths = [
            len(item.get("prompt", "").split())
            for item in self.prompts
        ]

        avg_prompt_length = (
            round(sum(prompt_lengths) / total_prompts, 2)
            if total_prompts
            else 0
        )

        categories = Counter(
            item.get("category", "general")
            for item in self.prompts
        )

        models = Counter(
            item.get("model", "unknown")
            for item in self.prompts
        )

        longest_prompt = (
            max(prompt_lengths)
            if prompt_lengths
            else 0
        )

        shortest_prompt = (
            min(prompt_lengths)
            if prompt_lengths
            else 0
        )

        return {
            "report_type": "prompt_analysis",
            "generated_at": datetime.utcnow().isoformat(),
            "total_prompts": total_prompts,
            "average_prompt_length": avg_prompt_length,
            "longest_prompt_words": longest_prompt,
            "shortest_prompt_words": shortest_prompt,
            "category_distribution": dict(categories),
            "model_distribution": dict(models),
        }