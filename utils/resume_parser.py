import pymupdf
from utils.privacy import remove_contact_details


def extract_resume_text(pdf_file):

    # Open the uploaded PDF
    document = pymupdf.open(stream=pdf_file.read(), filetype="pdf")

    # Extract text from all pages
    resume_text = ""

    for page in document:
        resume_text += page.get_text() + "\n"

    # Close the PDF
    document.close()

    # Remove personal contact details
    cleaned_text = remove_contact_details(resume_text)

    return cleaned_text