from datetime import datetime
from typing import Any, Dict, List

from app.core.prompt_builder import build_divorce_prompt
from app.integrations.gemini_client import GeminiClient


class AgentRunner:
    def __init__(self):
        self.gemini_client = GeminiClient()

    def get_form_schema(self) -> List[Dict[str, Any]]:
        return [
            {"key": "divorce_type", "label": "Boşanma Türü", "type": "select", "options": ["anlasmali", "cekismeli"], "required": True},
            {"key": "court_city", "label": "Mahkeme Şehri", "type": "text", "required": True},
            {"key": "plaintiff_full_name", "label": "Davacı Ad Soyad", "type": "text", "required": True},
            {"key": "plaintiff_tc", "label": "Davacı T.C. Kimlik No", "type": "text", "required": True},
            {"key": "plaintiff_address", "label": "Davacı Adres", "type": "textarea", "required": True},
            {"key": "defendant_full_name", "label": "Davalı Ad Soyad", "type": "text", "required": True},
            {"key": "defendant_tc", "label": "Davalı T.C. Kimlik No", "type": "text", "required": False},
            {"key": "defendant_address", "label": "Davalı Adres", "type": "textarea", "required": True},
            {"key": "marriage_date", "label": "Evlilik Tarihi", "type": "date", "required": True},
            {"key": "has_children", "label": "Müşterek Çocuk Var mı?", "type": "boolean", "required": True},
            {"key": "children_info", "label": "Çocuk Bilgileri", "type": "textarea", "required": False},
            {"key": "final_requests", "label": "Talep Özeti", "type": "textarea", "required": True},
            {"key": "agreement_summary", "label": "Anlaşmalı Hususlar", "type": "textarea", "required": False},
            {"key": "grounds", "label": "Boşanma Sebepleri / Vakıalar", "type": "textarea", "required": False},
            {"key": "evidence_list", "label": "Deliller", "type": "textarea", "required": False},
            {"key": "witness_list", "label": "Tanıklar", "type": "textarea", "required": False},
            {"key": "style_preference", "label": "Yazım Tercihi", "type": "text", "required": False}
        ]

    def _has_value(self, value: Any) -> bool:
        if value is None:
            return False
        else:
            if isinstance(value, str) and value.strip() == "":
                return False
            else:
                return True

    def _normalize_answers(self, answers: Dict[str, Any]) -> Dict[str, Any]:
        normalized_answers = answers.copy()

        divorce_type = str(normalized_answers.get("divorce_type", "")).strip().lower()
        normalized_answers["divorce_type"] = divorce_type

        has_children = normalized_answers.get("has_children")

        if isinstance(has_children, str):
            normalized_answers["has_children"] = has_children.strip().lower() in ["true", "1", "evet", "yes"]
        else:
            normalized_answers["has_children"] = bool(has_children)

        return normalized_answers

    def _calculate_marriage_days(self, marriage_date: str) -> int:
        try:
            start_date = datetime.strptime(marriage_date, "%Y-%m-%d").date()
            today = datetime.utcnow().date()
            return (today - start_date).days
        except Exception:
            return -1

    def _build_missing_fields(self, answers: Dict[str, Any]) -> List[str]:
        missing_fields = []

        common_required = [
            "divorce_type",
            "court_city",
            "plaintiff_full_name",
            "plaintiff_tc",
            "plaintiff_address",
            "defendant_full_name",
            "defendant_address",
            "marriage_date",
            "final_requests"
        ]

        for item in common_required:
            if not self._has_value(answers.get(item)):
                missing_fields.append(item)
            else:
                pass

        if "has_children" not in answers:
            missing_fields.append("has_children")
        else:
            pass

        if answers.get("has_children") is True:
            if not self._has_value(answers.get("children_info")):
                missing_fields.append("children_info")
            else:
                pass
        else:
            pass

        if answers.get("divorce_type") == "anlasmali":
            if not self._has_value(answers.get("agreement_summary")):
                missing_fields.append("agreement_summary")
            else:
                pass
        else:
            if answers.get("divorce_type") == "cekismeli":
                if not self._has_value(answers.get("grounds")):
                    missing_fields.append("grounds")
                else:
                    pass

                if not self._has_value(answers.get("evidence_list")):
                    missing_fields.append("evidence_list")
                else:
                    pass
            else:
                pass

        return missing_fields

    def _build_next_questions(self, missing_fields: List[str]) -> List[Dict[str, str]]:
        question_map = {
            "divorce_type": "Boşanma türü nedir? anlasmali mı cekismeli mi?",
            "court_city": "Mahkeme başlığında hangi şehir yer alacak?",
            "plaintiff_full_name": "Davacının adı soyadı nedir?",
            "plaintiff_tc": "Davacının T.C. kimlik numarası nedir?",
            "plaintiff_address": "Davacının açık adresi nedir?",
            "defendant_full_name": "Davalının adı soyadı nedir?",
            "defendant_address": "Davalının açık adresi nedir?",
            "marriage_date": "Evlilik tarihi nedir? YYYY-MM-DD formatında yaz.",
            "has_children": "Müşterek çocuk var mı?",
            "children_info": "Çocuk bilgilerini yazar mısın?",
            "final_requests": "Mahkemeden tam olarak hangi taleplerde bulunulacak?",
            "agreement_summary": "Anlaşmalı boşanma için tarafların mutabık kaldığı hususlar nedir?",
            "grounds": "Çekişmeli boşanma için vakıaları tarih sırasıyla yazar mısın?",
            "evidence_list": "Bu vakıalar hangi delillerle ispat edilecek?"
        }

        next_questions = []

        for field in missing_fields:
            next_questions.append({
                "field": field,
                "question": question_map.get(field, f"{field} alanını doldurur musun?")
            })

        return next_questions

    def _build_warnings(self, answers: Dict[str, Any]) -> List[str]:
        warnings = [
            "Bu çıktı hukuki taslak niteliğindedir.",
            "Girilmeyen hiçbir bilgi metne eklenmemelidir."
        ]

        if answers.get("divorce_type") == "anlasmali":
            marriage_days = self._calculate_marriage_days(answers.get("marriage_date", ""))

            if marriage_days != -1 and marriage_days < 365:
                warnings.append("Anlaşmalı boşanma için evliliğin en az 1 yıl sürmüş olması ayrıca kontrol edilmelidir.")
            else:
                pass
        else:
            pass

        return warnings

    def analyze(self, user_prompt: str, answers: Dict[str, Any]) -> Dict[str, Any]:
        normalized_answers = self._normalize_answers(answers)
        missing_fields = self._build_missing_fields(normalized_answers)
        warnings = self._build_warnings(normalized_answers)

        if len(missing_fields) > 0:
            return {
                "status": True,
                "mode": "questionnaire",
                "document_type": "",
                "warnings": warnings,
                "missing_fields": missing_fields,
                "next_questions": self._build_next_questions(missing_fields),
                "draft_title": "",
                "draft_text": ""
            }
        else:
            prompt = build_divorce_prompt(user_prompt, normalized_answers)
            ai_result = self.gemini_client.generate_json(prompt)

            if "warnings" not in ai_result or not isinstance(ai_result["warnings"], list):
                ai_result["warnings"] = warnings
            else:
                ai_result["warnings"] = warnings + ai_result["warnings"]

            ai_result["mode"] = "draft"

            return ai_result