import os

import httpx
from crewai import BaseLLM


class GroqJSON(BaseLLM):
    """Small text-only adapter. Keep provider secrets out of model fields."""

    schema_text: str

    def supports_function_calling(self):
        return False

    def call(self, messages, **kwargs):
        if isinstance(messages, str):
            messages = [{"role": "user", "content": messages}]
        chat = [{"role": m["role"], "content": m["content"]} for m in messages]
        # JSON mode valid JSON maangta hai. Schema ka check local Pydantic karega.
        chat.append(
            {
                "role": "user",
                "content": "Return only a JSON object matching this schema. "
                "No thought, prefix or markdown. " + self.schema_text,
            }
        )
        response = httpx.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": "Bearer " + os.environ["GROQ_API_KEY"]},
            json={
                "model": self.model,
                "messages": chat,
                "temperature": 0,
                "response_format": {"type": "json_object"},
            },
            timeout=30.0,
        )
        response.raise_for_status()
        return "Final Answer: " + response.json()["choices"][0]["message"]["content"]
