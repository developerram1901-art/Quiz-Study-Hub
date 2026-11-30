import os
import re
import random
import textwrap
import sqlite3
import uuid
import time
from datetime import datetime, timezone
from html import escape

import PyPDF2
from flask import Flask, render_template, request, send_file, jsonify, abort, session, url_for
from werkzeug.utils import secure_filename
from deep_translator import GoogleTranslator, MyMemoryTranslator
from langdetect import detect, LangDetectException
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from pptx import Presentation
import qrcode
import zipfile
import json
import shutil
import subprocess
# --------------------------------------------------
# Flask / folders / hosting settings
# --------------------------------------------------
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-before-deploying")
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.environ.get("DATA_DIR") or BASE_DIR
UPLOAD = os.path.join(DATA_DIR, "uploads")
CERT = os.path.join(DATA_DIR, "certificates")
ANSWER = os.path.join(DATA_DIR, "answer_keys")
DOWNLOADS_FOLDER = os.path.join(DATA_DIR, "downloads")
NOTES_FOLDER = os.path.join(BASE_DIR, "notes")  # GitHub-tracked study PDFs
DB_PATH = os.environ.get("DATABASE_PATH", os.path.join(DATA_DIR, "certificates.sqlite3"))

for folder in (UPLOAD, CERT, ANSWER, DOWNLOADS_FOLDER, NOTES_FOLDER):
    os.makedirs(folder, exist_ok=True)

def db():
    conn = sqlite3.connect(DB_PATH, timeout=30)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS certificates (
                certificate_id TEXT PRIMARY KEY,
                student_name TEXT NOT NULL,
                score INTEGER NOT NULL,
                total INTEGER NOT NULL,
                issued_at TEXT NOT NULL,
                filename TEXT NOT NULL
            )
        """)
init_db()

# Register custom font if provided; otherwise use built-in fonts.
try:
    font_path = os.path.join(BASE_DIR, "Times New Roman.ttf")
    if os.path.isfile(font_path):
        pdfmetrics.registerFont(TTFont("TimesNewRoman", font_path))
except Exception:
    pass

# --------------------------------------------------
# Helpers
# --------------------------------------------------
def save_uploaded_file(file, folder, allowed_extensions):
    if not file or not file.filename:
        return None
    filename = secure_filename(file.filename)
    if not filename or not filename.lower().endswith(allowed_extensions):
        return None
    # Random suffix prevents same-name uploads from overwriting one another.
    stem, ext = os.path.splitext(filename)
    filename = f"{stem[:70]}_{uuid.uuid4().hex[:10]}{ext.lower()}"
    path = os.path.join(folder, filename)
    file.save(path)
    return path

def save_uploaded_pdf(file, folder):
    return save_uploaded_file(file, folder, (".pdf",))

def safe_file_path(root_folder, relative_path):
    root = os.path.realpath(root_folder)
    full_path = os.path.realpath(os.path.join(root, relative_path))
    try:
        if os.path.commonpath([root, full_path]) != root:
            return None
    except ValueError:
        return None
    return full_path

def extract_pdf_text(pdf_path):
    reader = PyPDF2.PdfReader(pdf_path)
    return " ".join((page.extract_text() or "") for page in reader.pages).strip()


# --------------------------------------------------
# TRANSLATION SYSTEM - GOOGLE + MYMEMORY FALLBACK
# --------------------------------------------------

def split_translation_chunks(text, max_chars=450):
    """Text को छोटे हिस्सों में बाँटता है."""
    text = re.sub(r"\s+", " ", (text or "")).strip()

    if not text:
        return []

    sentences = re.split(r"(?<=[.!?।])\s+", text)
    chunks = []
    current = ""

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        if len(sentence) > max_chars:
            if current:
                chunks.append(current)
                current = ""

            for i in range(0, len(sentence), max_chars):
                chunks.append(sentence[i:i + max_chars])

            continue

        candidate = (current + " " + sentence).strip()

        if len(candidate) <= max_chars:
            current = candidate
        else:
            if current:
                chunks.append(current)
            current = sentence

    if current:
        chunks.append(current)

    return chunks


# MyMemory के supported language codes
MYMEMORY_LANGUAGES = {
    "en": "en-GB",
    "hi": "hi-IN",
    "mr": "mr-IN",
    "gu": "gu-IN",
    "ta": "ta-IN",
    "te": "te-IN",
    "kn": "kn-IN",
    "ml": "ml-IN",
    "bn": "bn-IN",
    "ur": "ur-PK",
    "es": "es-ES",
    "fr": "fr-FR",
    "de": "de-DE",
    "ar": "ar-SA",
    "ja": "ja-JP"
}


def get_mymemory_language_code(lang):
    """Language code को MyMemory format में बदलता है."""

    if not lang:
        raise ValueError("Source/Target language is missing")

    lang = lang.strip().lower()

    if lang == "auto":
        raise ValueError("Auto language must be detected first")

    return MYMEMORY_LANGUAGES.get(lang, lang)


def detect_source_language(text, source_lang):
    """Auto Detect होने पर source language पहचानता है."""

    if source_lang and source_lang != "auto":
        return get_mymemory_language_code(source_lang)

    detected = detect(text[:5000])

    return get_mymemory_language_code(detected)



def translate_text_safe(text, source_lang="auto", target_lang="hi"):
    if not text or not text.strip():
        return "", []

    chunks = split_translation_chunks(text, max_chars=450)

    translated_parts = []
    failed_parts = []

    try:
        mymemory_source = detect_source_language(text, source_lang)
        mymemory_target = get_mymemory_language_code(target_lang)
    except (ValueError, TypeError) as exc:
        app.logger.warning("Language detection failed: %s", exc)
        mymemory_source = None
        mymemory_target = None

    mymemory_blocked = False
    google_blocked = False

    def is_rate_limit_error(exc):
        message = str(exc).lower()
        keywords = [
            "too many requests",
            "rate limit",
            "429",
            "quota exceeded",
            "requests per second"
        ]
        return any(word in message for word in keywords)

    for chunk_index, chunk in enumerate(chunks, 1):
        result = None

        # First provider: MyMemory
        if mymemory_source and mymemory_target and not mymemory_blocked:
            try:
                translator = MyMemoryTranslator(
                    source=mymemory_source,
                    target=mymemory_target
                )

                result = translator.translate(chunk)

                if isinstance(result, str):
                    result = result.strip()

                if not result:
                    result = None

            except Exception as exc:
                app.logger.warning(
                    "MyMemory failed for chunk %s: %s",
                    chunk_index, exc
                )

                if is_rate_limit_error(exc):
                    mymemory_blocked = True
                    app.logger.warning(
                        "MyMemory disabled for remaining chunks due to rate limit."
                    )

        # Second provider: Google
        if not result and not google_blocked:
            try:
                translator = GoogleTranslator(
                    source=source_lang,
                    target=target_lang
                )

                result = translator.translate(chunk)

                if isinstance(result, str):
                    result = result.strip()

                if not result:
                    result = None

            except Exception as exc:
                app.logger.error(
                    "Google failed for chunk %s: %s",
                    chunk_index, exc
                )

                if is_rate_limit_error(exc):
                    google_blocked = True
                    app.logger.warning(
                        "Google disabled for remaining chunks due to rate limit."
                    )

        if result:
            translated_parts.append(result)
            app.logger.info("Translation successful: chunk %s", chunk_index)
        else:
            translated_parts.append(chunk)
            failed_parts.append(chunk_index)
            app.logger.error("Translation failed: chunk %s", chunk_index)

        # Stop making requests if both providers are rate limited.
        if mymemory_blocked and google_blocked:
            for remaining_index in range(chunk_index + 1, len(chunks) + 1):
                translated_parts.append(chunks[remaining_index - 1])
                failed_parts.append(remaining_index)

            app.logger.error(
                "Both translation providers are rate limited. "
                "Remaining chunks were kept in original language."
            )
            break

        time.sleep(5)

    return "\n\n".join(translated_parts), failed_parts


def translation_notice(failed_chunks):

    if not failed_chunks:
        return ""

    return (
        "कुछ हिस्सों का अनुवाद नहीं हो पाया (भाग: "
        + ", ".join(map(str, failed_chunks))
        + "). उन हिस्सों में मूल टेक्स्ट रखा गया है। "
        "कृपया थोड़ी देर बाद फिर कोशिश करें।"
    )


def generate_mcqs_from_pdf(pdf_path, limit=20):
    text = extract_pdf_text(pdf_path)
    sentences = re.split(r"(?<=[.!?])\s+", text)
    questions = []

    for sentence in sentences:
        sentence = re.sub(r"\s+", " ", sentence).strip()
        words = re.findall(r"\b[A-Za-z][A-Za-z-]{4,}\b", sentence)
        unique_words = list(dict.fromkeys(words))
        if len(unique_words) < 4:
            continue

        answer = random.choice(unique_words)
        question_text = sentence.replace(answer, "_____ ", 1)
        distractors = [word for word in unique_words if word != answer]
        options = random.sample(distractors, min(3, len(distractors)))
        options.append(answer)
        # Pad only with words found in this sentence; no duplicate options.
        options = list(dict.fromkeys(options))
        random.shuffle(options)

        questions.append({
            "question": question_text,
            "options": options,
            "answer": answer
        })
        if len(questions) >= limit:
            break
    return questions

# --------------------------------------------------
# Home / quiz generation
# --------------------------------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = (request.form.get("name") or "Student").strip()[:100] or "Student"
        pdf = request.files.get("pdf")
        path = save_uploaded_pdf(pdf, UPLOAD)
        if not path:
            return "Please upload a valid PDF file.", 400
        try:
            questions = generate_mcqs_from_pdf(path)
            if not questions:
                return "No questions could be generated. This PDF may be scanned/image-only or contain little extractable text.", 400
            # Per-user session instead of a global variable (avoids cross-user quiz mixups).
            session["quiz_questions"] = questions
            session["quiz_name"] = name
            return render_template("quiz.html", name=name, questions=questions)
        except Exception:
            app.logger.exception("Quiz PDF processing failed")
            return "PDF processing failed. Please check that the PDF is readable.", 500
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit_quiz():
    questions = session.get("quiz_questions", [])
    if not questions:
        return "Your quiz session expired. Please generate the quiz again.", 400

    name = (request.form.get("name") or session.get("quiz_name") or "Student").strip()[:100]
    score = sum(1 for i, q in enumerate(questions) if request.form.get(f"q{i}") == q.get("answer"))
    total = len(questions)

    cert_filename, certificate_id = create_certificate(name, score, total)
    session.pop("quiz_questions", None)
    session.pop("quiz_name", None)

    verification_url = url_for("verify_certificate", certificate_id=certificate_id, _external=True)
    return render_template(
        "result.html",
        name=name, score=score, total=total, cert=cert_filename,
        certificate_id=certificate_id, verification_url=verification_url
    )

# --------------------------------------------------
# Certificate PDF and QR verification
# --------------------------------------------------
def create_certificate(name, score, total):
    certificate_id = uuid.uuid4().hex.upper()
    issued_at = datetime.now(timezone.utc).astimezone().strftime("%d %B %Y, %I:%M %p")
    filename = f"certificate_{certificate_id}.pdf"
    pdf_path = os.path.join(CERT, filename)

    # QR leads to public verification page. Render's HTTPS URL is used after deployment.
    verify_url = url_for("verify_certificate", certificate_id=certificate_id, _external=True)
    qr_path = os.path.join(CERT, f"qr_{certificate_id}.png")
    qr_img = qrcode.make(verify_url)
    qr_img.save(qr_path)

    c = canvas.Canvas(pdf_path, pagesize=A4)
    w, h = A4

    c.setFillColor(HexColor("#f7f4ef"))
    c.rect(0, 0, w, h, fill=1, stroke=0)
    c.setStrokeColor(HexColor("#002147"))
    c.setLineWidth(5)
    c.rect(35, 35, w - 70, h - 70)
    c.setLineWidth(1)
    c.rect(48, 48, w - 96, h - 96)

    c.setFillColor(HexColor("#002147"))
    c.setFont("Times-Bold", 36)
    c.drawCentredString(w/2, h-125, "CERTIFICATE")
    c.setFont("Times-Roman", 19)
    c.setFillColor(HexColor("#444444"))
    c.drawCentredString(w/2, h-158, "OF ACHIEVEMENT")
    c.setStrokeColor(HexColor("#b18a45"))
    c.line(w/2-115, h-172, w/2+115, h-172)

    c.setFont("Times-Italic", 15)
    c.setFillColor(HexColor("#666666"))
    c.drawCentredString(w/2, h-210, "PROUDLY PRESENTED TO")
    c.setFont("Times-Bold", 27)
    c.setFillColor(HexColor("#002147"))
    c.drawCentredString(w/2, h-255, name[:60])

    c.setFont("Times-Roman", 13)
    c.setFillColor(HexColor("#555555"))
    description = "In recognition of successful completion and demonstrated achievement in the quiz."
    for i, line in enumerate(textwrap.wrap(description, 78)):
        c.drawCentredString(w/2, h-300-i*20, line)

    c.setFont("Times-Bold", 18)
    c.setFillColor(HexColor("#800000"))
    c.drawCentredString(w/2, h-365, f"Score: {score} / {total}")

    # Decorative seal
    seal_x, seal_y, seal_r = w/2, 205, 72
    c.setStrokeColor(HexColor("#002147"))
    c.setFillColor(HexColor("#e0e4f1"))
    c.circle(seal_x, seal_y, seal_r, fill=1)
    c.setFillColor(HexColor("#002147"))
    c.setFont("Times-Bold", 12)
    c.drawCentredString(seal_x, seal_y+9, "QUIZ & STUDY")
    c.drawCentredString(seal_x, seal_y-9, "ACHIEVEMENT")

    # QR code + label in bottom-right area
    c.drawImage(qr_path, w-145, 72, width=82, height=82, preserveAspectRatio=True, mask="auto")
    c.setFont("Helvetica", 7)
    c.setFillColor(HexColor("#333333"))
    c.drawCentredString(w-104, 64, "SCAN TO VERIFY")
    c.drawCentredString(w-104, 55, certificate_id[:12])

    c.setStrokeColor(HexColor("#777777"))
    c.line(80, 100, 220, 100)
    c.line(w-250, 100, w-130, 100)
    c.setFont("Times-Italic", 11)
    c.drawCentredString(150, 82, "Authorized Signature")
    c.drawCentredString(w-190, 82, f"Issued: {issued_at}")

    c.setFont("Helvetica", 7)
    c.drawCentredString(w/2, 62, f"Certificate ID: {certificate_id}")
    c.save()

    with db() as conn:
        conn.execute(
            "INSERT INTO certificates (certificate_id, student_name, score, total, issued_at, filename) VALUES (?, ?, ?, ?, ?, ?)",
            (certificate_id, name, score, total, issued_at, filename)
        )
    try:
        os.remove(qr_path)
    except OSError:
        pass
    return filename, certificate_id

@app.route("/verify/<certificate_id>")
def verify_certificate(certificate_id):
    certificate_id = certificate_id.upper()
    with db() as conn:
        row = conn.execute(
            "SELECT certificate_id, student_name, score, total, issued_at, filename FROM certificates WHERE certificate_id = ?",
            (certificate_id,)
        ).fetchone()

    if not row:
        return f"""<!doctype html><html><head><meta name="viewport" content="width=device-width">
        <title>Certificate Verification</title></head><body style="font-family:Arial;text-align:center;padding:35px">
        <h1 style="color:#b00020">Certificate Not Found</h1>
        <p>This certificate ID is not present in the official verification database.</p>
        <p>ID: {escape(certificate_id)}</p></body></html>""", 404

    return f"""<!doctype html><html><head><meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Certificate Verified</title></head>
    <body style="font-family:Arial;background:#f3f6fb;padding:20px">
    <main style="max-width:650px;margin:30px auto;background:white;padding:28px;border-radius:16px;box-shadow:0 5px 24px #0001">
    <h1 style="color:#147d42;text-align:center">✓ Valid Certificate</h1>
    <p style="text-align:center">This certificate was found in the official verification database.</p>
    <hr><p><b>Certificate ID:</b> {escape(row['certificate_id'])}</p>
    <p><b>Student:</b> {escape(row['student_name'])}</p>
    <p><b>Score:</b> {row['score']} / {row['total']}</p>
    <p><b>Issued:</b> {escape(row['issued_at'])}</p>
    <p style="text-align:center;margin-top:25px"><a href="{url_for('download', filename=row['filename'])}">Download certificate PDF</a></p>
    </main></body></html>"""

@app.route("/download/<path:filename>")
def download(filename):
    full_path = safe_file_path(CERT, filename)
    if not full_path or not os.path.isfile(full_path):
        abort(404)
    return send_file(full_path, as_attachment=True, download_name=os.path.basename(full_path))

# --------------------------------------------------
# PDF translation
# --------------------------------------------------
@app.route("/pdf_speech", methods=["GET", "POST"])
def pdf_speech():
    translated = ""
    notice = ""
    selected_lang = "en"
    if request.method == "POST":
        selected_lang = request.form.get("lang", "en")
        pdf = request.files.get("pdf")
        path = save_uploaded_pdf(pdf, UPLOAD)
        if not path:
            return "Please upload a valid PDF.", 400
        try:
            original_text = extract_pdf_text(path)
            if not original_text:
                notice = "PDF में पढ़ने योग्य टेक्स्ट नहीं मिला। Scanned PDF के लिए OCR आवश्यक है।"
            elif selected_lang == "en":
                translated = original_text
            else:
                translated, failed_chunks = translate_text_safe(original_text, "auto", selected_lang)
                notice = translation_notice(failed_chunks)
        except Exception:
            app.logger.exception("PDF reading/translation failed")
            notice = "PDF पढ़ने में समस्या हुई। कृपया दूसरी PDF या फिर से प्रयास करें।"
    return render_template("pdf_speech.html", text=translated, notice=notice, selected_lang=selected_lang)

# --------------------------------------------------
# Notes viewer
# --------------------------------------------------
@app.route("/viewer", defaults={"subpath": ""})
@app.route("/viewer/<path:subpath>")
def viewer(subpath=""):
    current_path = safe_file_path(NOTES_FOLDER, subpath)
    if not current_path or not os.path.isdir(current_path):
        abort(404)
    folders, pdfs = [], []
    try:
        for item in os.listdir(current_path):
            full_path = os.path.join(current_path, item)
            if os.path.isdir(full_path):
                folders.append(item)
            elif item.lower().endswith(".pdf"):
                pdfs.append(item)
    except PermissionError:
        abort(403)
    return render_template("viewer.html", folders=sorted(folders), pdfs=sorted(pdfs), subpath=subpath)

@app.route("/view_pdf/<path:filepath>")
def view_pdf(filepath):
    full_path = safe_file_path(NOTES_FOLDER, filepath)
    if not full_path or not os.path.isfile(full_path) or not full_path.lower().endswith(".pdf"):
        abort(404)
    return send_file(full_path, mimetype="application/pdf")

# --------------------------------------------------
# Live speech page
# --------------------------------------------------
@app.route("/live_speech")
def live_speech():
    return render_template("live_speech.html")

# --------------------------------------------------
# Translate API
# --------------------------------------------------
@app.route("/translate", methods=["POST"])
def translate_api():
    data = request.get_json(silent=True) or {}
    source_text = str(data.get("text", "")).strip()
    source_lang = data.get("source", "auto")
    target_lang = data.get("target", "en")
    if not source_text:
        return jsonify(error="Please enter text."), 400
    if len(source_text) > 30000:
        return jsonify(error="Text is too long (maximum 30,000 characters)."), 413
    try:
        translated, failed_chunks = translate_text_safe(source_text, source_lang, target_lang)
        return jsonify(translatedText=translated, notice=translation_notice(failed_chunks))
    except Exception:
        app.logger.exception("Translate API failed")
        return jsonify(error="Translation service is temporarily unavailable. Please try again."), 502

# --------------------------------------------------
# Live translate
# --------------------------------------------------
@app.route("/live_translate", methods=["GET", "POST"])
def live_translate():
    translated_text = ""
    notice = ""
    source_text = ""
    source_lang, target_lang = "auto", "hi"
    languages = {
        "auto": "Auto Detect", "en": "English", "hi": "Hindi", "mr": "Marathi",
        "gu": "Gujarati", "ta": "Tamil", "te": "Telugu", "kn": "Kannada",
        "ml": "Malayalam", "bn": "Bengali", "ur": "Urdu", "es": "Spanish",
        "fr": "French", "de": "German", "ar": "Arabic", "ja": "Japanese"
    }
    if request.method == "POST":
        source_text = request.form.get("source_text", "")[:30000]
        source_lang = request.form.get("source_lang", "auto")
        target_lang = request.form.get("target_lang", "hi")
        if source_text.strip():
            try:
                translated_text, failed_chunks = translate_text_safe(source_text, source_lang, target_lang)
                notice = translation_notice(failed_chunks)
            except Exception:
                app.logger.exception("Live translation failed")
                notice = "Translation service is temporarily unavailable. Please try again."
    return render_template("live_translate.html", source_text=source_text,
        translated_text=translated_text, notice=notice, source_lang=source_lang,
        target_lang=target_lang, languages=languages)

# --------------------------------------------------
# AI pages
# --------------------------------------------------
@app.route("/Ai_tools")
def Ai_tools():
    return render_template("Ai_tools.html")

@app.route("/helpuseAi")
def helpuseAi():
    return render_template("helpuseAi.html")

# --------------------------------------------------
# --------------------------------------------------

# --------------------------------------------------
# POWERPOINT READER + TRANSLATION (.ppt and .pptx)
# --------------------------------------------------

PPT_JOBS_FOLDER = os.path.join(UPLOAD, "ppt_jobs")
os.makedirs(PPT_JOBS_FOLDER, exist_ok=True)


def extract_text_from_ppt(file_path):

    prs = Presentation(file_path)

    slides_text = []

    for slide in prs.slides:

        slide_parts = []

        for shape in slide.shapes:

            # Normal text and text boxes
            if hasattr(shape, "text") and shape.text.strip():
                slide_parts.append(shape.text.strip())

            # Table content
            if getattr(shape, "has_table", False):

                for row in shape.table.rows:

                    row_text = " | ".join(
                        cell.text.strip()
                        for cell in row.cells
                    )

                    if row_text.strip():
                        slide_parts.append(row_text)

        slides_text.append("\n".join(slide_parts))

    return slides_text


def convert_ppt_to_pptx(file_path):

    # .pptx does not require conversion
    if file_path.lower().endswith(".pptx"):
        return file_path

    # Legacy .ppt requires LibreOffice
    soffice = shutil.which("soffice")

    if not soffice:
        soffice = shutil.which("libreoffice")

    if not soffice:
        raise RuntimeError(
            "Old .ppt format requires LibreOffice. "
            "Install LibreOffice to read .ppt files. "
            "You can upload .pptx directly without it."
        )

    output_folder = os.path.dirname(file_path)

    result = subprocess.run(
        [
            soffice,
            "--headless",
            "--convert-to",
            "pptx",
            "--outdir",
            output_folder,
            file_path
        ],
        capture_output=True,
        text=True,
        timeout=120
    )

    converted_file = os.path.splitext(file_path)[0] + ".pptx"

    if not os.path.isfile(converted_file):
        raise RuntimeError(
            "PowerPoint conversion failed. "
            + result.stderr[:500]
        )

    return converted_file


def split_ppt_translation_text(text, max_chars=450):

    text = (text or "").strip()

    if not text:
        return []

    chunks = []
    current = ""

    paragraphs = text.splitlines()

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        if len(paragraph) > max_chars:

            if current:
                chunks.append(current)
                current = ""

            for i in range(0, len(paragraph), max_chars):
                chunks.append(paragraph[i:i + max_chars])

            continue

        candidate = (current + "\n" + paragraph).strip()

        if len(candidate) <= max_chars:
            current = candidate

        else:

            if current:
                chunks.append(current)

            current = paragraph

    if current:
        chunks.append(current)

    return chunks


def ppt_job_path(job_id):

    # Only allow generated UUID identifiers
    try:
        job_id = str(uuid.UUID(job_id))
    except (ValueError, TypeError, AttributeError):
        return None

    return os.path.join(PPT_JOBS_FOLDER, job_id + ".json")


def save_ppt_job(job_id, job):

    path = ppt_job_path(job_id)

    if not path:
        raise ValueError("Invalid job ID")

    with open(path, "w", encoding="utf-8") as f:
        json.dump(job, f, ensure_ascii=False)


def load_ppt_job(job_id):

    path = ppt_job_path(job_id)

    if not path or not os.path.isfile(path):
        return None

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


@app.route("/ppt_reader", methods=["GET", "POST"])
def ppt_reader():

    slides = []
    error = None
    filename = ""
    job_id = ""

    languages = {
        "hi": "Hindi",
        "mr": "Marathi",
        "gu": "Gujarati",
        "en": "English",
        "ta": "Tamil",
        "te": "Telugu",
        "kn": "Kannada",
        "ml": "Malayalam",
        "bn": "Bengali",
        "ur": "Urdu",
        "es": "Spanish",
        "fr": "French",
        "de": "German",
        "ar": "Arabic",
        "ja": "Japanese"
    }

    if request.method == "POST":

        ppt_file = request.files.get("ppt")

        if not ppt_file or not ppt_file.filename:

            error = "Please select a PowerPoint file."

        elif not ppt_file.filename.lower().endswith(
            (".ppt", ".pptx")
        ):

            error = "Please upload a .ppt or .pptx file."

        else:

            filename = secure_filename(ppt_file.filename)

            try:

                saved_path = save_uploaded_file(
                    ppt_file,
                    UPLOAD,
                    (".ppt", ".pptx")
                )

                if not saved_path:
                    raise ValueError("Unable to save uploaded file.")

                converted_path = convert_ppt_to_pptx(saved_path)

                # Validate PPTX ZIP structure
                if not zipfile.is_zipfile(converted_path):
                    raise ValueError("Invalid PowerPoint file.")

                slides = extract_text_from_ppt(converted_path)

                if not slides:
                    raise ValueError("No slides found.")

                job_id = str(uuid.uuid4())

                job = {
                    "filename": filename,
                    "slides": slides,
                    "translations": [""] * len(slides),
                    "translated": [False] * len(slides),
                    "target_lang": "hi"
                }

                save_ppt_job(job_id, job)

            except Exception as e:

                app.logger.exception("PPT reading failed")

                error = str(e)

    return render_template(
        "ppt_reader.html",
        slides=slides,
        error=error,
        filename=filename,
        job_id=job_id,
        languages=languages
    )



@app.route("/ppt_translate_next", methods=["POST"])
def ppt_translate_next():

    data = request.get_json(silent=True) or {}

    job_id = data.get("job_id", "")
    target_lang = data.get("target_lang", "hi")
    slide_index = data.get("slide_index", 0)

    try:
        slide_index = int(slide_index)
    except (ValueError, TypeError):
        return jsonify(error="Invalid slide index."), 400

    job = load_ppt_job(job_id)

    if not job:
        return jsonify(
            error="Presentation job not found. Please upload again."
        ), 404

    slides = job.get("slides", [])

    if slide_index < 0 or slide_index >= len(slides):
        return jsonify(error="Invalid slide number."), 400

    allowed_languages = {
        "hi", "mr", "gu", "en", "ta", "te",
        "kn", "ml", "bn", "ur", "es", "fr",
        "de", "ar", "ja"
    }

    if target_lang not in allowed_languages:
        return jsonify(error="Invalid language."), 400

    original = slides[slide_index]

    if not original.strip():
        job["translations"][slide_index] = ""
        job["translated"][slide_index] = True
        save_ppt_job(job_id, job)

        return jsonify(
            success=True,
            slide_index=slide_index,
            translation="",
            message="This slide contains no text.",
            completed=sum(job["translated"]),
            total=len(slides)
        )

    try:
        app.logger.info(
            "Starting PPT translation: slide %s, language %s",
            slide_index + 1,
            target_lang
        )

        # Reuse existing Google + MyMemory translation system.
        translated_text, failed_chunks = translate_text_safe(
            original,
            source_lang="auto",
            target_lang=target_lang
        )

        job["translations"][slide_index] = translated_text
        job["translated"][slide_index] = True
        job["target_lang"] = target_lang

        save_ppt_job(job_id, job)

        notice = translation_notice(failed_chunks)

        return jsonify(
            success=True,
            slide_index=slide_index,
            translation=translated_text,
            notice=notice,
            failed_chunks=failed_chunks,
            partial=bool(failed_chunks),
            completed=sum(job["translated"]),
            total=len(slides)
        )

    except Exception:
        app.logger.exception("PPT translation failed")

        return jsonify(
            success=False,
            error=(
                "Translation service is temporarily unavailable. "
                "Please wait and try again."
            )
        ), 502


@app.route("/ppt_get_translation", methods=["POST"])
def ppt_get_translation():

    data = request.get_json(silent=True) or {}

    job = load_ppt_job(data.get("job_id", ""))

    if not job:
        return jsonify(error="Presentation not found."), 404

    slide_index = data.get("slide_index", 0)

    try:
        slide_index = int(slide_index)
    except (ValueError, TypeError):
        return jsonify(error="Invalid slide number."), 400

    if slide_index < 0 or slide_index >= len(job["slides"]):
        return jsonify(error="Invalid slide number."), 400

    return jsonify(
        original=job["slides"][slide_index],
        translation=job["translations"][slide_index],
        translated=job["translated"][slide_index]
    )


@app.route("/ppt_download_translation", methods=["POST"])
def ppt_download_translation():

    data = request.get_json(silent=True) or {}

    job = load_ppt_job(data.get("job_id", ""))

    if not job:
        return jsonify(error="Presentation not found."), 404

    filename = os.path.splitext(job["filename"])[0]

    output_file = os.path.join(
        DOWNLOADS_FOLDER,
        secure_filename(filename) + "_translated.txt"
    )

    with open(output_file, "w", encoding="utf-8") as f:

        for index, original in enumerate(job["slides"]):

            f.write("=" * 60 + "\n")
            f.write(f"SLIDE {index + 1}\n")
            f.write("=" * 60 + "\n\n")

            f.write("ORIGINAL TEXT:\n")
            f.write(original + "\n\n")

            f.write("TRANSLATION:\n")
            f.write(job["translations"][index] or "Not translated")
            f.write("\n\n")

    return send_file(
        output_file,
        as_attachment=True,
        download_name=filename + "_translated.txt"
    )



# --------------------------------------------------
# Health check and errors
# --------------------------------------------------
@app.route("/health")
def health():
    return jsonify(status="ok", time=datetime.now(timezone.utc).isoformat())

@app.errorhandler(404)
def not_found(_error):
    return "Page or file not found.", 404

@app.errorhandler(413)
def too_large(_error):
    return "Upload too large. Maximum file size is 25 MB.", 413

if __name__ == "__main__":
    # For local development only. Render uses gunicorn; do not run debug mode.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
