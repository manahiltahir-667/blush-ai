
from pypdf import PdfReader


def extract_text_from_pdf(file_path):
    """
    Extract text from a PDF document, page by page.
    """

    try:
        reader = PdfReader(file_path)

        if reader.is_encrypted:
            return {
                "success": False,
                "message": "This PDF is password-protected.",
                "text": "",
                "pages": []
            }

        extracted_pages = []

        for page_number, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text() or ""

            extracted_pages.append({
                "page": page_number,
                "content": page_text.strip()
            })

        full_text = "\n\n".join(
            f"Page {page['page']}:\n{page['content']}"
            for page in extracted_pages
            if page["content"]
        )

        if not full_text.strip():
            return {
                "success": False,
                "message": "No readable text found. This PDF may be scanned.",
                "text": "",
                "pages": extracted_pages
            }

        return {
            "success": True,
            "message": "PDF extracted successfully.",
            "text": full_text,
            "pages": extracted_pages
        }

    except Exception as error:
        return {
            "success": False,
            "message": f"PDF reading failed: {error}",
            "text": "",
            "pages": []
        }
