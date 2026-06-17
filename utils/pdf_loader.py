from pypdf import PdfReader


def load_pdf(uploaded_file):

    pdf_reader = PdfReader(uploaded_file)

    text = ""

    for page in pdf_reader.pages:

        page_text = page.extract_text()

        if page_text:

            text += page_text + "\n"

    page_count = len(pdf_reader.pages)
    word_count = len(text.split())
    character_count = len(text)

    return text, page_count, word_count, character_count