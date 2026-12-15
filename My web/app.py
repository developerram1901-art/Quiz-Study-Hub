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
from flask import Flask, render_template, render_template_string, request, send_file, jsonify, abort, session, url_for
from werkzeug.utils import secure_filename
from deep_translator import GoogleTranslator, MyMemoryTranslator
from langdetect import detect, LangDetectException
from reportlab.lib.pagesizes import A4, landscape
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

def public_url(endpoint, **values):
    """Build stable public URLs for QR codes when deployed behind Render's proxy."""
    path = url_for(endpoint, **values)
    base_url = os.environ.get("PUBLIC_BASE_URL", "").strip().rstrip("/")
    if base_url:
        return base_url + path
    # Fallback for local development. On Render, set PUBLIC_BASE_URL to the
    # exact https://your-service.onrender.com address.
    return url_for(endpoint, _external=True, **values)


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

    verification_url = public_url("verify_certificate", certificate_id=certificate_id)
    return render_template(
        "result.html",
        name=name, score=score, total=total, cert=cert_filename,
        certificate_id=certificate_id, verification_url=verification_url
    )
@app.route('/index2')
def index2():
    return render_template('index2.html')
# --------------------------------------------------
# Certificate PDF and QR verification
# --------------------------------------------------
def create_certificate(name, score, total):
    """Create a polished landscape certificate with a working QR verification link."""
    certificate_id = uuid.uuid4().hex.upper()
    issued_at = datetime.now(timezone.utc).astimezone().strftime("%d %B %Y, %I:%M %p")
    filename = f"certificate_{certificate_id}.pdf"
    pdf_path = os.path.join(CERT, filename)

    verify_url = public_url("verify_certificate", certificate_id=certificate_id)
    qr_path = os.path.join(CERT, f"qr_{certificate_id}.png")
    qrcode.make(verify_url).save(qr_path)

    page = landscape(A4)
    c = canvas.Canvas(pdf_path, pagesize=page)
    w, h = page
    navy = HexColor("#142B4A")
    gold = HexColor("#C49A45")
    pale = HexColor("#F8F6F0")
    ink = HexColor("#26364A")
    muted = HexColor("#667386")

    # Warm paper background and elegant double frame.
    c.setFillColor(pale)
    c.rect(0, 0, w, h, fill=1, stroke=0)
    c.setStrokeColor(navy)
    c.setLineWidth(5)
    c.rect(23, 23, w-46, h-46, fill=0, stroke=1)
    c.setStrokeColor(gold)
    c.setLineWidth(1.4)
    c.rect(33, 33, w-66, h-66, fill=0, stroke=1)

    # Corner ornaments.
    for x, y, sx, sy in [(48,48,1,1),(w-48,48,-1,1),(48,h-48,1,-1),(w-48,h-48,-1,-1)]:
        c.setStrokeColor(gold)
        c.setLineWidth(2)
        c.line(x, y, x+22*sx, y)
        c.line(x, y, x, y+22*sy)

    # Small brand line and title.
    c.setFillColor(navy)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(w/2, h-72, "QUIZ STUDY HUB")
    c.setFillColor(gold)
    c.setFont("Times-Bold", 34)
    c.drawCentredString(w/2, h-119, "CERTIFICATE")
    c.setFillColor(navy)
    c.setFont("Times-Roman", 17)
    c.drawCentredString(w/2, h-146, "OF ACHIEVEMENT")
    c.setStrokeColor(gold)
    c.setLineWidth(1.5)
    c.line(w/2-105, h-160, w/2+105, h-160)

    c.setFillColor(muted)
    c.setFont("Helvetica", 11)
    c.drawCentredString(w/2, h-190, "THIS CERTIFICATE IS PROUDLY PRESENTED TO")

    # Fit long student names within the certificate width.
    display_name = (name or "Student").strip()[:100] or "Student"
    name_font_size = 29
    while name_font_size > 17 and pdfmetrics.stringWidth(display_name, "Times-Bold", name_font_size) > w-150:
        name_font_size -= 1
    c.setFillColor(navy)
    c.setFont("Times-Bold", name_font_size)
    c.drawCentredString(w/2, h-235, display_name)

    c.setFillColor(ink)
    c.setFont("Helvetica", 11)
    c.drawCentredString(w/2, h-270, "For successfully completing the quiz and demonstrating knowledge and learning.")

    # Score panel.
    c.setFillColor(HexColor("#EEF1F6"))
    c.roundRect(w/2-115, h-330, 230, 39, 10, fill=1, stroke=0)
    c.setFillColor(navy)
    c.setFont("Helvetica-Bold", 15)
    c.drawCentredString(w/2, h-316, f"SCORE   {score} / {total}")
    percentage = round((score / total) * 100) if total else 0
    c.setFillColor(muted)
    c.setFont("Helvetica", 9)
    c.drawCentredString(w/2, h-344, f"{percentage}% PERFORMANCE")

    # Gold achievement seal.
    seal_x, seal_y, seal_r = w/2, 105, 35
    c.setFillColor(HexColor("#F3E7C9"))
    c.setStrokeColor(gold)
    c.setLineWidth(2)
    c.circle(seal_x, seal_y, seal_r, fill=1, stroke=1)
    c.setStrokeColor(gold)
    c.setLineWidth(0.8)
    c.circle(seal_x, seal_y, seal_r-5, fill=0, stroke=1)
    c.setFillColor(navy)
    c.setFont("Helvetica-Bold", 8)
    c.drawCentredString(seal_x, seal_y+4, "ACHIEVED")
    c.drawCentredString(seal_x, seal_y-7, "★  ★  ★")

    # Creator signature and issue date.
    # A styled text signature is used so no separate signature image is required.
    c.setFillColor(navy)
    c.setFont("Times-Italic", 19)
    c.drawCentredString(149, 98, "RR Sakore")
    c.setStrokeColor(muted)
    c.setLineWidth(0.8)
    c.line(78, 91, 220, 91)
    c.setFillColor(ink)
    c.setFont("Helvetica", 8.5)
    c.drawCentredString(149, 77, "Authorized Signature")
    c.setFillColor(muted)
    c.setFont("Helvetica", 8)
    c.drawCentredString(149, 62, f"Date: {issued_at}")

    # QR code stays linked to the public certificate verification route.
    c.drawImage(qr_path, w-132, 55, width=70, height=70, preserveAspectRatio=True, mask="auto")
    c.setFillColor(navy)
    c.setFont("Helvetica-Bold", 7)
    c.drawCentredString(w-97, 46, "SCAN TO VERIFY")
    c.setFillColor(muted)
    c.setFont("Helvetica", 6.5)
    c.drawRightString(w-65, 58, f"ID: {certificate_id[:16]}")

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

    preview_url = url_for("view_certificate_pdf", filename=row["filename"])
    download_url = url_for("download", filename=row["filename"])
    return f"""<!doctype html><html><head><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Certificate Verified</title>
    <style>
      *{{box-sizing:border-box}} body{{font-family:Arial,sans-serif;background:#f3f6fb;margin:0;padding:18px;color:#17233d}}
      main{{max-width:900px;margin:22px auto;background:#fff;padding:25px;border-radius:18px;box-shadow:0 8px 30px #00000012}}
      .verified{{text-align:center;color:#147d42;margin:4px 0 8px}} .details{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px;margin:20px 0}}
      .detail{{background:#f4f7fc;padding:13px;border-radius:10px;overflow-wrap:anywhere}} .label{{display:block;color:#68768b;font-size:12px;margin-bottom:5px}}
      .preview{{width:100%;height:min(72vh,720px);border:1px solid #dbe2ee;border-radius:10px;background:#f8fafc}}
      .actions{{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin-top:18px}}
      .actions a{{background:#244fbd;color:white;text-decoration:none;padding:12px 18px;border-radius:9px;font-weight:bold}}
      .actions a.secondary{{background:#eaf0ff;color:#244fbd}}
    </style></head>
    <body><main>
      <h1 class="verified">✓ Valid Certificate</h1>
      <p style="text-align:center">This certificate has been verified in the official database.</p>
      <section class="details">
        <div class="detail"><span class="label">CERTIFICATE ID</span><b>{escape(row['certificate_id'])}</b></div>
        <div class="detail"><span class="label">STUDENT NAME</span><b>{escape(row['student_name'])}</b></div>
        <div class="detail"><span class="label">SCORE</span><b>{row['score']} / {row['total']}</b></div>
        <div class="detail"><span class="label">ISSUED</span><b>{escape(row['issued_at'])}</b></div>
      </section>
      <h2 style="font-size:19px">Certificate Preview</h2>
      <iframe class="preview" src="{preview_url}" title="Verified certificate PDF"></iframe>
      <div class="actions"><a href="{download_url}">Download Certificate PDF</a><a class="secondary" href="{preview_url}" target="_blank" rel="noopener">Open PDF separately</a></div>
    </main></body></html>"""

@app.route("/certificate-preview/<path:filename>")
def view_certificate_pdf(filename):
    full_path = safe_file_path(CERT, filename)
    if not full_path or not os.path.isfile(full_path) or not filename.lower().endswith(".pdf"):
        abort(404)
    return send_file(full_path, mimetype="application/pdf", as_attachment=False, download_name=os.path.basename(full_path))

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
@app.route("/games")
def games():
    return render_template("games.html")
@app.route("/helpuseAi")
def helpuseAi():
    return render_template("helpuseAi.html")


@app.route("/all")
def all():
    return render_template("all.html")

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
# PUBLIC WEBSITE GUIDE (visitor-friendly; no coding details)
# --------------------------------------------------
@app.route("/website-guide")
def website_guide():
    return render_template_string("""
<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Quiz Study Hub | Website Guide</title>
<style>
:root{--ink:#17233d;--muted:#60708c;--blue:#3157d5;--bg:#f4f7ff;--card:#fff}
*{box-sizing:border-box}body{margin:0;font-family:Arial, sans-serif;background:var(--bg);color:var(--ink);line-height:1.65}
header{background:linear-gradient(135deg,#152b68,#4269e8);color:white;padding:48px 20px;text-align:center}
header h1{font-size:clamp(28px,5vw,44px);margin:0 0 8px}header p{max-width:760px;margin:0 auto;color:#e7edff}
main{max-width:1100px;margin:28px auto;padding:0 16px}
.intro,.feature,.creator{background:var(--card);border-radius:18px;padding:22px;box-shadow:0 8px 28px #1d32600d}
.intro{margin-bottom:22px}.features{display:grid;grid-template-columns:repeat(auto-fit,minmax(245px,1fr));gap:16px}
.feature h3{margin:8px 0;color:#2447b5}.emoji{font-size:30px}.feature p{margin:8px 0;color:var(--muted)}
.tag{display:inline-block;background:#edf1ff;color:#2949b5;padding:4px 10px;border-radius:30px;font-size:12px;font-weight:bold}
.creator{margin:24px 0;background:linear-gradient(135deg,#fff,#edf2ff);border:1px solid #dce5ff}
.creator h2{margin-top:0;color:#2447b5}.creator strong{color:#1c347f}
.flow{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:9px;margin:16px 0}
.flow span{background:#edf1ff;color:#2447b5;padding:10px 14px;border-radius:12px;font-weight:bold}
.flow b{color:#8090b8}
a.back{display:inline-block;margin:0 0 24px;background:#3157d5;color:white;text-decoration:none;padding:10px 16px;border-radius:10px}
footer{text-align:center;padding:22px;color:var(--muted)}
</style>
</head>
<body>
<header>
  <h1>Welcome to Quiz Study Hub</h1>
  <p>सीखने, अभ्यास करने और जानकारी को आसान तरीके से समझने के लिए आपका डिजिटल साथी। यहाँ हर सुविधा का उद्देश्य पढ़ाई को सरल, सुविधाजनक और रोचक बनाना है।</p>
</header>
<main>
<a class="back" href="{{ url_for('index') }}">← वापस वेबसाइट पर जाएँ</a>
<section class="intro">
  <span class="tag">आपकी वेबसाइट का परिचय</span>
  <h2>Quiz Study Hub क्या है?</h2>
  <p>Quiz Study Hub एक learning platform है जहाँ विद्यार्थी अपने PDF से अभ्यास प्रश्न बना सकते हैं, पढ़ाई के नोट्स देख सकते हैं, अलग-अलग भाषाओं में सामग्री समझ सकते हैं और अपनी उपलब्धि का प्रमाणपत्र प्राप्त कर सकते हैं। इसका उद्देश्य सीखने की प्रक्रिया को अधिक आसान और उपयोगी बनाना है।</p>
  <h3>वेबसाइट का सरल Flow</h3>
  <div class="flow">
    <span>वेबसाइट खोलें</span><b>→</b><span>अपनी सुविधा चुनें</span><b>→</b>
    <span>फाइल / जानकारी दें</span><b>→</b><span>परिणाम देखें</span>
  </div>
</section>
<section class="features">
  <article class="feature"><div class="emoji">🎤</div><h3>Speech & Voice सुविधा</h3><p>जहाँ Voice सुविधा उपलब्ध हो, वहाँ उपयोगकर्ता बोलकर जानकारी दे सकते हैं या आवाज़ से जुड़ी सुविधा का उपयोग कर सकते हैं। इससे हाथों से टाइप करने की जरूरत कम हो सकती है और सीखना अधिक सहज बनता है।</p><p><strong>फायदा:</strong> सुविधा, समय की बचत और बोलकर अभ्यास करने का अवसर।</p></article>
  <article class="feature"><div class="emoji">📄</div><h3>PDF Reader & PDF Text</h3><p>अपनी PDF सामग्री अपलोड करके उसमें मौजूद पढ़ने योग्य टेक्स्ट को देख सकते हैं। यह सुविधा नोट्स और अध्ययन सामग्री को डिजिटल रूप में समझने में मदद करती है।</p><p><strong>फायदा:</strong> पढ़ाई की सामग्री एक जगह देखना और दोबारा उपयोग करना आसान।</p></article>
  <article class="feature"><div class="emoji">🌐</div><h3>PDF Translation</h3><p>PDF में उपलब्ध टेक्स्ट को चुनी हुई भाषा में अनुवाद करने की सुविधा। इससे दूसरी भाषा में लिखी सामग्री समझने में मदद मिलती है।</p><p><strong>फायदा:</strong> भाषा की कठिनाई कम होती है और अधिक विद्यार्थी सामग्री समझ पाते हैं।</p></article>
  <article class="feature"><div class="emoji">💬</div><h3>Live Translation</h3><p>टेक्स्ट लिखकर स्रोत और लक्ष्य भाषा चुनें और अनुवाद प्राप्त करें। कुछ भाषाओं में यह सुविधा बातचीत या संदेश समझने में मददगार हो सकती है।</p><p><strong>फायदा:</strong> अलग-अलग भाषाओं के बीच संवाद और समझ आसान।</p></article>
  <article class="feature"><div class="emoji">📚</div><h3>Study Notes Library</h3><p>वेबसाइट पर उपलब्ध Notes सेक्शन में विषय या फोल्डर के अनुसार रखी PDF सामग्री देखी जा सकती है। PDF खोलकर सीधे पढ़ाई शुरू करें।</p><p><strong>फायदा:</strong> अध्ययन सामग्री व्यवस्थित रहती है और जल्दी मिल जाती है।</p></article>
  <article class="feature"><div class="emoji">🖥️</div><h3>PowerPoint Reader</h3><p>PowerPoint प्रस्तुति की स्लाइडों में मौजूद टेक्स्ट और टेबल की जानकारी पढ़ने और समर्थित भाषाओं में अनुवाद करने में मदद करता है।</p><p><strong>फायदा:</strong> Presentation की सामग्री समझना और भाषा के अनुसार पढ़ना आसान।</p></article>
  <article class="feature"><div class="emoji">📝</div><h3>PDF से Quiz बनाना</h3><p>अपनी पढ़ने योग्य PDF अपलोड करें। वेबसाइट उसमें से उपलब्ध टेक्स्ट के आधार पर अभ्यास के लिए बहुविकल्पीय प्रश्न तैयार करती है।</p><p><strong>फायदा:</strong> पढ़े हुए विषय का अभ्यास और अपनी तैयारी जाँचना आसान।</p></article>
  <article class="feature"><div class="emoji">🏆</div><h3>Result & Certificate</h3><p>Quiz पूरा करने के बाद अपना स्कोर देखें। उपलब्धि के लिए PDF प्रमाणपत्र बनाया जाता है, जिसमें QR आधारित सत्यापन सुविधा भी है।</p><p><strong>फायदा:</strong> अपनी प्रगति देखना और उपलब्धि का रिकॉर्ड रखना।</p></article>
  <article class="feature"><div class="emoji">🤖</div><h3>AI Tools & Help</h3><p>AI Tools और Help सेक्शन में उपलब्ध सुविधाओं को खोजें और उनके उपयोग की जानकारी प्राप्त करें।</p><p><strong>फायदा:</strong> सीखने के नए तरीकों और डिजिटल सहायक सुविधाओं तक पहुँच।</p></article>
</section>
<section class="creator">
  <span class="tag">About the Creator</span>
 <h2>
  इस वेबसाइट के निर्माता –
  <span class="creator-name" id="creatorName">Ramchandra Sakore</span>
</h2>

<style>
.creator-name {
    display: inline-block;
    background: linear-gradient(90deg, #00c6ff, #7b2ff7, #ff4ecd, #00c6ff);
    background-size: 300% auto;
    background-clip: text;
    -webkit-background-clip: text;
    color: transparent;
    animation: nameGlow 3s linear infinite, nameFloat 2s ease-in-out infinite;
    cursor: pointer;
}

@keyframes nameGlow {
    to { background-position: 300% center; }
}

@keyframes nameFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-5px); }
}
</style>

<script>
const creator = document.getElementById("creatorName");

creator.addEventListener("click", function () {
    creator.style.animation = "none";
    void creator.offsetWidth;
    creator.style.animation =
        "nameGlow 3s linear infinite, nameFloat 2s ease-in-out infinite";
});
</script>
  <p><strong>AI Instructor | 3 Years of Experience</strong></p>
  <p>मुझे नई तकनीकों, Artificial Intelligence और शिक्षा को सरल बनाने वाले डिजिटल साधनों में गहरी रुचि है। मेरा मानना है कि सीखना हर व्यक्ति के लिए आसान, रोचक और सबकी पहुँच में होना चाहिए। इसी सोच के साथ Quiz Study Hub को एक ऐसा मंच बनाने का प्रयास किया गया है जहाँ विद्यार्थी अभ्यास कर सकें, अपनी भाषा में सामग्री समझ सकें और आत्मविश्वास के साथ आगे बढ़ सकें।</p>
  <p>मेरा उद्देश्य केवल तकनीक दिखाना नहीं, बल्कि तकनीक की मदद से लोगों के सीखने और आगे बढ़ने के अवसर बढ़ाना है। मैं लगातार सीखने, नए विचार अपनाने और उपयोगकर्ताओं के अनुभव को बेहतर बनाने में विश्वास रखता हूँ।</p>
  <p><strong>“सीखना कभी बंद मत करो, क्योंकि हर नया ज्ञान एक नई संभावना खोलता है।”</strong></p>
</section>
</main>
<footer>Quiz Study Hub • Learn • Practice • Grow</footer>
</body>
</html>
    """)


# Add a small floating circular information button to HTML pages.
@app.after_request
def add_website_guide_button(response):
    if response.mimetype == "text/html" and response.status_code == 200:
        try:
            html = response.get_data(as_text=True)
            if "/website-guide" not in request.path and "website-guide-float" not in html:
                widget = """
<style>
#website-guide-float{position:fixed;right:22px;bottom:22px;width:54px;height:54px;border-radius:50%;
background:#3157d5;color:#fff;display:flex;align-items:center;justify-content:center;
font:bold 28px Arial;text-decoration:none;box-shadow:0 5px 18px #0003;z-index:99999;
border:3px solid #fff;transition:transform .2s}
#website-guide-float:hover{transform:scale(1.08);background:#203fa8}
</style>
<a id="website-guide-float" href="/website-guide" title="Website की जानकारी" aria-label="Website की जानकारी">i</a>
"""
                if "</body>" in html.lower():
                    pos = html.lower().rfind("</body>")
                    html = html[:pos] + widget + html[pos:]
                else:
                    html += widget
                response.set_data(html)
        except Exception:
            app.logger.exception("Could not add website guide button")
    return response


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
