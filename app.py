from flask import Flask, render_template, request
import markdown
import bleach

from ai_engine import (
    analyze_resume,
    career_chat,
    generate_interview
)

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 6 * 1024 * 1024

MAX_PDF_SIZE = 5 * 1024 * 1024


# AI Response Formatting
@app.template_filter("format_ai")
def format_ai(text):

    html = markdown.markdown(
        text or "",
        extensions=["extra", "sane_lists"]
    )

    clean_html = bleach.clean(
        html,
        tags=[
            "h1", "h2", "h3", "h4",
            "h5", "h6",
            "p", "strong", "b", "em",
            "ul", "ol", "li",
            "br", "hr", "code", "pre",
            "blockquote", "table",
            "thead", "tbody", "tr",
            "th", "td"
        ],
        attributes={},
        strip=True
    )

    return clean_html


# Home Page
@app.route("/")
def home():

    return render_template("index.html")


# AI Resume Analyzer
@app.route("/resume", methods=["GET", "POST"])
def resume():

    result = None
    error = None

    if request.method == "POST":

        file = request.files.get("resume")

        if not file:
            file = request.files.get("file")

        if not file or not file.filename:

            error = "Please upload a resume."

        elif not file.filename.lower().endswith(".pdf"):

            error = "Please upload a PDF file only."

        else:

            try:

                pdf_data = file.read()

                if not pdf_data:

                    error = "The uploaded PDF is empty."

                elif len(pdf_data) > MAX_PDF_SIZE:

                    error = "PDF size must be less than 5 MB."

                elif not pdf_data.startswith(b"%PDF-"):

                    error = "Invalid PDF file."

                else:

                    result = analyze_resume(pdf_data)

                    if not result:

                        error = "No AI response received."

            except Exception:

                app.logger.exception(
                    "Resume analysis failed"
                )

                error = (
                    "Unable to analyze the resume. "
                    "Please try again."
                )

    return render_template(
        "resume.html",
        result=result,
        analysis=result,
        error=error
    )


# AI Career Chatbot
@app.route("/chat", methods=["GET", "POST"])
def chat():

    result = None
    error = None
    message = ""

    if request.method == "POST":

        message = request.form.get(
            "message", ""
        ).strip()

        if not message:

            error = "Please enter your question."

        else:

            try:

                result = career_chat(message)

                if not result:

                    error = "No AI response received."

            except Exception:

                app.logger.exception(
                    "Career chatbot failed"
                )

                error = (
                    "Unable to generate a response. "
                    "Please try again."
                )

    return render_template(
        "chat.html",
        result=result,
        response=result,
        message=message,
        error=error
    )


# Interview Preparation
@app.route("/interview", methods=["GET", "POST"])
def interview():

    result = None
    error = None
    role = ""

    if request.method == "POST":

        role = request.form.get(
            "role", ""
        ).strip()

        if not role:

            error = "Please enter a job role."

        else:

            try:

                result = generate_interview(role)

                if not result:

                    error = "No interview questions received."

            except Exception:

                app.logger.exception(
                    "Interview generation failed"
                )

                error = (
                    "Unable to generate interview questions. "
                    "Please try again."
                )

    return render_template(
        "interview.html",
        result=result,
        questions=result,
        role=role,
        error=error
    )


# File Size Error
@app.errorhandler(413)
def file_too_large(error):

    return render_template(
        "resume.html",
        result=None,
        analysis=None,
        error="Maximum PDF file size is 5 MB."
    ), 413


# Run Application
if __name__ == "__main__":

    app.run(debug=False)