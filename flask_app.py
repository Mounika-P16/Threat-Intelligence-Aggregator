from flask import (
    Flask,
    render_template,
    request,
    redirect,
    flash,
    send_from_directory,
    send_file
)

import os

from modules.parser import parse_file
from modules.validator import get_indicator_type
from modules.normalizer import normalize_indicators
from modules.correlator import correlate_indicators
from modules.statistics import calculate_statistics
from modules.blocklist import generate_blocklists
from report_generator import generate_report

app = Flask(__name__)

app.secret_key = "threatintel"

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "output"
REPORT_FOLDER = "reports"

ALLOWED_EXTENSIONS = {
    "csv",
    "txt",
    "json",
    "xlsx",
    "docx",
    "pdf"
}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        if "file" not in request.files:
            flash("No file selected.")
            return redirect(request.url)

        file = request.files["file"]

        if file.filename == "":
            flash("Please choose a file.")
            return redirect(request.url)

        if file and allowed_file(file.filename):

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                file.filename
            )

            file.save(filepath)

            # Parse uploaded indicators
            raw_indicators = parse_file(filepath)

            # Correlate indicators
            correlated = correlate_indicators(raw_indicators)

            # Remove duplicates
            indicators = normalize_indicators(raw_indicators)

            # Detect IOC type
            results = []

            for item in indicators:
                results.append({
                    "indicator": item,
                    "type": get_indicator_type(item)
                })

            # Calculate statistics
            stats = calculate_statistics(results)

            # Generate blocklists
            generate_blocklists(results)

            # Generate report
            generate_report(stats, correlated)

            return render_template(
    "dashboard.html",
    indicators=results,
    correlation=correlated,
    stats=stats,
    total=len(results),
    filename=file.filename
)

        flash("Only CSV, TXT, JSON, XLSX, DOCX and PDF files are allowed.")
        return redirect(request.url)

    return render_template("upload.html")


@app.route("/dashboard")
def dashboard():

    return render_template(
    "dashboard.html",
    indicators=[],
    correlation=[],
    stats={
        "total": 0,
        "ip": 0,
        "domain": 0,
        "url": 0,
        "email": 0,
        "hash": 0
    },
    total=0,
    filename=None
)

@app.route("/report")
def report():
    return render_template("report.html")


@app.route("/download/<filename>")
def download_file(filename):
    return send_from_directory(
        OUTPUT_FOLDER,
        filename,
        as_attachment=True
    )

@app.route("/download_report")
def download_report():

    report_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "reports",
        "threat_report.txt"
    )

    if not os.path.exists(report_path):
        return f"Report not found: {report_path}"

    return send_file(
        report_path,
        as_attachment=True,
        download_name="threat_report.txt"
    )

if __name__ == "__main__":
    app.run(debug=True)