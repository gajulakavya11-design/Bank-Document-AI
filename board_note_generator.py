from docx import Document
import os


def replace_placeholder(paragraph, key, value):
    if key in paragraph.text:
        paragraph.text = paragraph.text.replace(
            key,
            str(value)
        )


def create_board_note(data):

    template_path = os.path.join(
        os.getcwd(),
        "Template",
        "board_note_template.docx"
    )

    print("========== DEBUG ==========")
    print("Current Folder:", os.getcwd())
    print("Template Path:", template_path)
    print("File Exists:", os.path.exists(template_path))
    print("===========================")

    doc = Document(template_path)

    placeholders = {
        "{{reference_no}}": data.get("reference_no", ""),
        "{{department}}": data.get("department", ""),
        "{{note_date}}": data.get("note_date", ""),
        "{{critical_theme}}": data.get("critical_theme", ""),
        "{{agenda_number}}": data.get("agenda_number", ""),
        "{{meeting_date}}": data.get("meeting_date", ""),
        "{{purpose}}": data.get("purpose", ""),
        "{{periodicity}}": data.get("periodicity", ""),
        "{{subject}}": data.get("subject", ""),
        "{{scope_of_note}}": data.get("scope_of_note", ""),
        "{{executive_summary}}": data.get("executive_summary", ""),
        "{{content_of_note}}": data.get("content_of_note", ""),
        "{{prepared_by}}": data.get("prepared_by", ""),
        "{{approved_by}}": data.get("approved_by", "")
    }

    for paragraph in doc.paragraphs:
        for key, value in placeholders.items():
            replace_placeholder(
                paragraph,
                key,
                value
            )

    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for key, value in placeholders.items():
                    if key in cell.text:
                        cell.text = cell.text.replace(
                            key,
                            str(value)
                        )

    output_file = os.path.join(
        os.getcwd(),
        "generated_board_note.docx"
    )

    doc.save(output_file)

    print("Generated File:", output_file)

    return output_file