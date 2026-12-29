import fitz


def extract_resume_text(uploaded_file):

    pdf_document = fitz.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    )

    resume_text = ""

    for page in pdf_document:
        resume_text += page.get_text()

    pdf_document.close()

    return resume_text