import os
import re
from flask import Flask, render_template, request, send_from_directory, url_for
from main import MarketResearchAgent

app = Flask(__name__, static_folder="static", template_folder="templates")
agent = MarketResearchAgent()


def _extract_report_filename(result_text: str, label: str = "File") -> str | None:
    match = re.search(rf"{re.escape(label)}:\s*(reports[\\/][^\n]+)", result_text)
    if not match:
        return None
    filename = os.path.basename(match.group(1).replace('\\', '/'))
    return filename


@app.route("/", methods=["GET", "POST"])
def index():
    query = ""
    result = None
    report_url = None
    pdf_url = None

    if request.method == "POST":
        query = request.form.get("query", "").strip()
        if query:
            result = agent.research(query)
            filename = _extract_report_filename(result)
            if filename:
                report_url = url_for("report_file", filename=filename)
            pdf_filename = _extract_report_filename(result, "PDF File")
            if pdf_filename:
                pdf_url = url_for("report_file", filename=pdf_filename)

    return render_template(
        "index.html",
        query=query,
        result=result,
        report_url=report_url,
        pdf_url=pdf_url,
    )


@app.route("/reports/<path:filename>")
def report_file(filename: str):
    return send_from_directory("reports", filename)


@app.route("/health")
def health():
    return "OK", 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
