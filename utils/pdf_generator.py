import re
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)


# --------------------------------------------------
# 1. Extract Overall Interview Score
# --------------------------------------------------

def extract_score(feedback, provided_score):

    # Prefer the score mentioned in the overall analysis.
    match = re.search(
        r'Overall Interview Score.*?(\d+(?:\.\d+)?)\s*/\s*10',
        feedback,
        re.IGNORECASE | re.DOTALL
    )

    if match:
        return match.group(1)

    # Fallback: find the first score out of 10.
    match = re.search(
        r'(\d+(?:\.\d+)?)\s*/\s*10',
        feedback
    )

    if match:
        return match.group(1)

    return str(provided_score)


# --------------------------------------------------
# 2. Format Inline Markdown
# --------------------------------------------------

def format_inline_markdown(text):

    text = escape(text)

    # Bold formatting
    text = re.sub(
        r'\*\*(.+?)\*\*',
        r'<b>\1</b>',
        text
    )

    # Italic formatting
    text = re.sub(
        r'(?<!\*)\*([^*]+)\*(?!\*)',
        r'<i>\1</i>',
        text
    )

    # Inline code formatting
    text = re.sub(
        r'`([^`]+)`',
        r'<font name="Courier">\1</font>',
        text
    )

    return text


# --------------------------------------------------
# 3. Prepare Feedback Text
# --------------------------------------------------

def prepare_feedback(feedback):

    feedback = feedback.replace("\r\n", "\n")

    # Separate horizontal lines.
    feedback = re.sub(
        r'\s*---+\s*',
        '\n',
        feedback
    )

    # Separate main Markdown headings.
    feedback = re.sub(
        r'\s*(?=###\s)',
        '\n',
        feedback
    )

    # Separate Day headings.
    feedback = re.sub(
        r'\s+(?=(?:#\s*)?Day\s+\d+\s*:)',
        '\n',
        feedback,
        flags=re.IGNORECASE
    )

    # Separate bullet points without splitting bold text.
    feedback = re.sub(
        r'(?<!\*)\s+\*(?!\*)\s+',
        '\n* ',
        feedback
    )

    return feedback


# --------------------------------------------------
# 4. Format AI Feedback for PDF
# --------------------------------------------------

def format_feedback(feedback, styles):

    content = []

    feedback = prepare_feedback(feedback)

    lines = feedback.splitlines()

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Remove Markdown bullet symbols for classification.
        clean_line = re.sub(
            r'^[•●▪]\s*',
            '',
            line
        ).strip()

        # Remove a single Markdown bullet prefix.
        is_bullet = clean_line.startswith(("* ", "- "))

        if is_bullet:
            clean_line = clean_line[2:].strip()

        # ------------------------------------------
        # Main Section Headings
        # ------------------------------------------

        if clean_line.startswith("###"):

            heading = clean_line.lstrip("#").strip()

            content.append(Spacer(1, 8))

            content.append(
                Paragraph(
                    format_inline_markdown(heading),
                    styles["SectionHeading"]
                )
            )

        # ------------------------------------------
        # Day Headings
        # ------------------------------------------

        elif re.match(
            r'^#*\s*Day\s+\d+\s*:',
            clean_line,
            re.IGNORECASE
        ):

            heading = clean_line.lstrip("#").strip()

            content.append(
                Paragraph(
                    format_inline_markdown(heading),
                    styles["DayHeading"]
                )
            )

        # ------------------------------------------
        # Bullet Points
        # ------------------------------------------

        elif is_bullet:

            content.append(
                Paragraph(
                    format_inline_markdown(clean_line),
                    styles["FeedbackBullet"],
                    bulletText="•"
                )
            )

        # ------------------------------------------
        # Normal Paragraphs
        # ------------------------------------------

        else:

            content.append(
                Paragraph(
                    format_inline_markdown(clean_line),
                    styles["BodyTextCustom"]
                )
            )

    return content


# --------------------------------------------------
# 5. Generate Interview PDF Report
# --------------------------------------------------

def generate_interview_report(
    student_name,
    job_role,
    score,
    feedback
):

    buffer = BytesIO()

    # PDF document configuration
    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45,
        title="AI Placement Mock Interview Report",
        author="AI Placement Mock Interviewer"
    )

    styles = getSampleStyleSheet()

    # ------------------------------------------
    # Report Title
    # ------------------------------------------

    styles.add(
        ParagraphStyle(
            name="ReportTitle",
            parent=styles["Title"],
            fontSize=20,
            leading=26,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#17365D"),
            spaceAfter=20
        )
    )

    # ------------------------------------------
    # Main Section Heading
    # ------------------------------------------

    styles.add(
        ParagraphStyle(
            name="SectionHeading",
            parent=styles["Heading2"],
            fontSize=13,
            leading=18,
            textColor=colors.HexColor("#17365D"),
            spaceBefore=12,
            spaceAfter=8,
            keepWithNext=True
        )
    )

    # ------------------------------------------
    # Day Heading
    # ------------------------------------------

    styles.add(
        ParagraphStyle(
            name="DayHeading",
            parent=styles["Heading3"],
            fontSize=12,
            leading=16,
            textColor=colors.HexColor("#24527A"),
            spaceBefore=10,
            spaceAfter=6,
            keepWithNext=True
        )
    )

    # ------------------------------------------
    # Normal Paragraph
    # ------------------------------------------

    styles.add(
        ParagraphStyle(
            name="BodyTextCustom",
            parent=styles["Normal"],
            fontSize=10,
            leading=15,
            spaceAfter=7
        )
    )

    # ------------------------------------------
    # Bullet Point
    # ------------------------------------------

    styles.add(
        ParagraphStyle(
            name="FeedbackBullet",
            parent=styles["Normal"],
            fontSize=10,
            leading=15,
            leftIndent=18,
            firstLineIndent=0,
            bulletIndent=5,
            spaceAfter=6
        )
    )

    content = []

    # Extract actual interview score.
    actual_score = extract_score(
        feedback,
        score
    )

    # ------------------------------------------
    # Add Report Title
    # ------------------------------------------

    content.append(
        Paragraph(
            "AI Placement Mock Interview Report",
            styles["ReportTitle"]
        )
    )

    content.append(Spacer(1, 10))

    # ------------------------------------------
    # Candidate Information
    # ------------------------------------------

    content.append(
        Paragraph(
            f"<b>Student Name:</b> {escape(str(student_name))}",
            styles["BodyTextCustom"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Job Role:</b> {escape(str(job_role))}",
            styles["BodyTextCustom"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Interview Score:</b> {escape(actual_score)}/10",
            styles["BodyTextCustom"]
        )
    )

    content.append(Spacer(1, 15))

    # ------------------------------------------
    # Interview Feedback
    # ------------------------------------------

    content.append(
        Paragraph(
            "Interview Feedback",
            styles["SectionHeading"]
        )
    )

    content.extend(
        format_feedback(
            feedback,
            styles
        )
    )

    # ------------------------------------------
    # Page Number
    # ------------------------------------------

    def add_page_number(canvas, document):

        canvas.saveState()

        canvas.setFont("Helvetica", 9)
        canvas.setFillColor(colors.grey)

        canvas.drawCentredString(
            A4[0] / 2,
            25,
            f"Page {document.page}"
        )

        canvas.restoreState()

    # Generate PDF
    pdf.build(
        content,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number
    )

    buffer.seek(0)

    return buffer