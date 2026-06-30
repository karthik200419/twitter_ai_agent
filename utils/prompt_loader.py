from pathlib import Path


class PromptLoader:

    PROMPT_DIR = Path("prompts")

    @staticmethod
    def load(filename):

        file_path = PromptLoader.PROMPT_DIR / filename

        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()