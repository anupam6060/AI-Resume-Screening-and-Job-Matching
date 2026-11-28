
from pypdf import PdfReader
from io import BytesIO


def extract_resume_text(uploaded_file):
    """Extract readable text from an uploaded PDF resume."""

    try:
        pdf_bytes = uploaded_file.read()
        pdf_file = BytesIO(pdf_bytes)

        reader = PdfReader(pdf_file)

        if reader.is_encrypted:
            return {
                "success": False,
                "text": "",
                "error": "Password-protected PDF"
            }

        extracted_text = []

        for page in reader.pages:
            page_text = page.extract_text() or ""
            extracted_text.append(page_text)

        full_text = "\n".join(extracted_text).strip()

        if not full_text:
            return {
                "success": False,
                "text": "",
                "error": "No readable text found. PDF may be scanned."
            }

        return {
            "success": True,
            "text": full_text,
            "error": None
        }

    except Exception as error:
        return {
            "success": False,
            "text": "",
            "error": str(error)
        }
