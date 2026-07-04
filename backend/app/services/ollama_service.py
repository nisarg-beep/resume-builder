import requests


class OllamaService:

    OLLAMA_URL = "http://localhost:11434/api/chat"

    @classmethod
    def generate_resume_content(
        cls,
        model: str,
        prompt: str
    ) -> str:

        payload = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False
        }

        response = requests.post(
            cls.OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        data = response.json()

        return data["message"]["content"]