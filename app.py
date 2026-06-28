import os
from flask import Flask, request, jsonify, render_template
from parser import parse_resume
from database import init_db, save_resume, get_all_resumes

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    if "resume" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["resume"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    if not file.filename.endswith(".pdf"):
        return jsonify({"error": "Only PDF files allowed"}), 400

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    result = parse_resume(filepath)
    save_resume(result)

    return jsonify(result)

@app.route("/resumes", methods=["GET"])
def resumes():
    all_resumes = get_all_resumes()
    result = []
    for r in all_resumes:
        result.append({
            "id": r[0],
            "name": r[1],
            "email": r[2],
            "phone": r[3],
            "skills": r[4],
            "education": r[5],
            "uploaded_at": r[6]
        })
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
    