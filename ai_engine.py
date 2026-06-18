import ollama


def ask_ai(prompt):

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def fill_template(document_text):

    prompt = f"""
Extract board note information from the document.

Return ONLY VALID JSON.

STRICT RULES:
- No explanation
- No markdown
- No ```json
- No text before JSON
- No text after JSON
- If value not found return ""

JSON FORMAT:

{{
  "reference_no": "",
  "department": "",
  "note_date": "",
  "critical_theme": "",
  "agenda_number": "",
  "meeting_date": "",
  "purpose": "",
  "periodicity": "",
  "subject": "",
  "scope_of_note": "",
  "executive_summary": "",
  "content_of_note": "",
  "prepared_by": "",
  "approved_by": ""
}}

Document:
{document_text}
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def ask_document_question(document_text, question):

    prompt = f"""
Document:
{document_text}

Question:
{question}

Answer only from the document.
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]