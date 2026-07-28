from flask import Flask, render_template, request
import os

from utils.pdf_extractor import extract_text_from_pdf
from utils.analyzer import (
    analyze_skills,
    generate_feedback,
    calculate_ats_score,
    detect_sections
)


app = Flask(__name__)


UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


os.makedirs(UPLOAD_FOLDER, exist_ok=True)



@app.route("/")
def home():

    return render_template("index.html")



@app.route("/analyze", methods=["POST"])
def analyze():

    try:

        resume = request.files.get("resume")

        job_description = request.form.get("job")


        # Check file
        if resume is None or resume.filename == "":

            return render_template(
                "index.html",
                error="Please upload a resume."
            )


        # Check PDF
        if not resume.filename.lower().endswith(".pdf"):

            return render_template(
                "index.html",
                error="Only PDF files are supported."
            )


        filepath = os.path.join(
            UPLOAD_FOLDER,
            resume.filename
        )


        resume.save(filepath)



        resume_text = extract_text_from_pdf(
            filepath
        )


        if len(resume_text.strip()) < 50:

            return render_template(
                "index.html",
                error="Could not extract enough text from this PDF."
            )



        skills = analyze_skills(
            resume_text
        )


        sections = detect_sections(
            resume_text
        )


        score = calculate_ats_score(
            resume_text,
            job_description
        )


        feedback = generate_feedback(
            score,
            skills,
            sections
        )



        return render_template(
            "index.html",
            score=score,
            skills=skills,
            sections=sections,
            feedback=feedback
        )


    except Exception as e:


        return render_template(
            "index.html",
            error=f"Something went wrong: {str(e)}"
        )




if __name__ == "__main__":

    app.run(debug=True)