import json
from google import genai

from app.core.config import settings


class GeminiClient:
    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise Exception("GEMINI_API_KEY bulunamadı. .env dosyasını kontrol et.")

        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)

    def _clean_text(self, text: str) -> str:
        cleaned_text = text.strip()

        if cleaned_text.startswith("```json"):
            cleaned_text = cleaned_text.replace("```json", "", 1).strip()

        if cleaned_text.startswith("```"):
            cleaned_text = cleaned_text.replace("```", "", 1).strip()

        if cleaned_text.endswith("```"):
            cleaned_text = cleaned_text[:-3].strip()

        return cleaned_text

    def _extract_json(self, text: str) -> dict:
        if not text:
            raise Exception("Gemini boş yanıt döndürdü.")

        cleaned_text = self._clean_text(text)

        try:
            return json.loads(cleaned_text)
        except Exception:
            first_brace = cleaned_text.find("{")
            last_brace = cleaned_text.rfind("}")

            if first_brace == -1 or last_brace == -1 or last_brace <= first_brace:
                raise Exception("Gemini geçerli JSON döndürmedi.")

            json_text = cleaned_text[first_brace:last_brace + 1]

            try:
                return json.loads(json_text)
            except Exception as ex:
                raise Exception(f"JSON parse edilemedi: {str(ex)}")

    def generate_json(self, prompt: str) -> dict:
        response = self.client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt
        )

        response_text = getattr(response, "text", None)

        if not response_text:
            raise Exception("Model metin üretmedi.")

        return self._extract_json(response_text)