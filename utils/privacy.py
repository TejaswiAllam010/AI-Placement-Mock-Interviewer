import re

def remove_contact_details(text):

    # Remove email addresses
    text = re.sub(
        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
        '[EMAIL REMOVED]',
        text
    )

    # Remove phone numbers
    text = re.sub(
        r'\b\d{10}\b',
        '[PHONE NUMBER REMOVED]',
        text
    )

    return text