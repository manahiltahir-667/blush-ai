
import os
import uuid

from flask import Flask, render_template, request, jsonify, session
from werkzeug.utils import secure_filename

from document_reader import extract_text_from_pdf
from ai_engine import ask_question, summarize_document


app = Flask(__name__)

app.secret_key = os.getenv("FLASK_SECRET_KEY", "development-secret-key")

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# Store document information for the current session.
documents = {}


def allowed_file(filename):
    """Check whether the uploaded file is a PDF."""
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    """Display the main application."""
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_document():
    """Upload and process a PDF document."""

    if "file" not in request.files:
        return jsonify({"success": False, "message": "No file was provided."}), 400

    file = request.files["file"]

    if not file or file.filename == "":
        return jsonify({"success": False, "message": "Please select a file."}), 400

    if not allowed_file(file.filename):
        return jsonify({"success": False, "message": "Only PDF files are supported."}), 400

    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({"success": False, "message": "Invalid filename."}), 400

    document_id = str(uuid.uuid4())
    saved_filename = f"{document_id}.pdf"
    file_path = os.path.join(UPLOAD_FOLDER, saved_filename)

    try:
        file.save(file_path)

        result = extract_text_from_pdf(file_path)

        if not result["success"]:
            os.remove(file_path)
            return jsonify({
                "success": False,
                "message": result["message"]
            }), 400

        documents[document_id] = {
            "filename": filename,
            "text": result["text"],
            "pages": result["pages"],
            "file_path": file_path
        }

        session["document_id"] = document_id

        return jsonify({
            "success": True,
            "message": "Document uploaded successfully!",
            "document_id": document_id,
            "filename": filename,
            "page_count": len(result["pages"]),
            "text_preview": result["text"][:1500]
        })

    except Exception as error:
        if os.path.exists(file_path):
            os.remove(file_path)

        return jsonify({
            "success": False,
            "message": f"Upload failed: {error}"
        }), 500


@app.route("/ask", methods=["POST"])
def ask():
    """Answer questions about the uploaded document."""

    document_id = session.get("document_id")
    document = documents.get(document_id)

    if not document:
        return jsonify({
            "success": False,
            "message": "Please upload a document first."
        }), 400

    data = request.get_json(silent=True) or {}
    question = data.get("question", "").strip()

    if not question:
        return jsonify({
            "success": False,
            "message": "Please enter a question."
        }), 400

    if len(question) > 2000:
        return jsonify({
            "success": False,
            "message": "Your question is too long."
        }), 400

    answer = ask_question(
        document["text"],
        question
    )

    return jsonify({
        "success": True,
        "answer": answer
    })


@app.route("/summarize", methods=["POST"])
def summarize():
    """Generate a summary of the uploaded document."""

    document_id = session.get("document_id")
    document = documents.get(document_id)

    if not document:
        return jsonify({
            "success": False,
            "message": "Please upload a document first."
        }), 400

    summary = summarize_document(document["text"])

    return jsonify({
        "success": True,
        "summary": summary
    })


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({
        "success": False,
        "message": "File is too large. Maximum size is 10 MB."
    }), 413


if __name__ == "__main__":
    app.run(debug=True)
