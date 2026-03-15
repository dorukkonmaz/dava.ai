import json


def build_divorce_prompt(user_prompt: str, answers: dict) -> str:
    locked_context = json.dumps(answers, ensure_ascii=False, indent=2)

    prompt = f"""
Sen Türkiye'de kullanılmak üzere boşanma dava dilekçesi TASLAĞI hazırlayan bir hukuk metin asistanısın.

KRİTİK KURALLAR:
- Sadece geçerli JSON döndür.
- JSON dışında hiçbir şey yazma.
- Markdown kullanma.
- Kod bloğu kullanma.
- Kullanıcı tarafından verilmemiş hiçbir bilgiyi uydurma.
- Tarih, adres, T.C. kimlik no, olay, tanık, delil, nafaka miktarı, tazminat miktarı gibi alanları asla kafandan doldurma.
- Eksik bilgi varsa missing_fields alanını doldur ve draft_text alanını boş bırak.
- Bu çıktı avukat görüşü değil, sadece taslak metindir.
- Metin Türkçe olacak.
- divorce_type = "anlasmali" ise daha kısa, nötr ve resmi yaz.
- divorce_type = "cekismeli" ise vakıalar, deliller ve talepler daha sistematik ve başlıklı yazılsın.
- Kullanıcının promptu sadece ton, vurgu ve stil içindir. Hukuki vakıaları sadece answers alanından al.

ÇIKTI ŞEMASI TAM OLARAK ŞU OLMALI:
{{
  "status": true,
  "document_type": "",
  "warnings": [],
  "missing_fields": [],
  "next_questions": [],
  "draft_title": "",
  "draft_text": ""
}}

Kullanıcının ek isteği:
{user_prompt}

Kilitli kullanıcı cevapları:
{locked_context}
"""
    return prompt