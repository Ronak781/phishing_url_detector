from flask import Flask, request, render_template
from datetime import datetime
import joblib
from features import extract_features
from alert import send_warning_email

model = joblib.load("model.joblib")
app = Flask(__name__)

total_scans = 0
safe_count = 0
phishing_count = 0
recent_scans = []

@app.route("/", methods=["POST", "GET"])
def home():
    global total_scans, safe_count, phishing_count, recent_scans
    status = ""
    url = ""

    if request.method == "POST":
        url = request.form.get("url")
        name = request.form.get("name")
        email = request.form.get("email")

        if url == "":
            status = "Please enter a URL"
        elif not url.startswith("http://") and not url.startswith("https://"):
            status = "Please enter full URL with http:// or https://"
        else:
            data = [extract_features(url)]
            result = model.predict(data)
            scan_time = datetime.now().strftime("%d %b %Y, %I:%M %p")

            if result[0] == 0:
                status = "Safe Link"
                safe_count = safe_count + 1
                alert_text = "Not Needed"
            elif result[0] == 1:
                status = "Phishing Link"
                phishing_count = phishing_count + 1
                send_warning_email(url, name, email)
                alert_text = "Email Sent"
            else:
                status = "Error"
                alert_text = "None"

            if status == "Safe Link" or status == "Phishing Link":
                total_scans = total_scans + 1
                recent_scans.insert(0, {
                    "time": scan_time,
                    "url": url,
                    "status": status,
                    "alert": alert_text
                })
                recent_scans = recent_scans[:10]

    if total_scans > 0:
        safe_percent = round((safe_count / total_scans) * 100, 1)
        phishing_percent = round((phishing_count / total_scans) * 100, 1)
    else:
        safe_percent = 0
        phishing_percent = 0

    return render_template(
        "index.html",
        status=status,
        url=url,
        total_scans=total_scans,
        safe_count=safe_count,
        phishing_count=phishing_count,
        safe_percent=safe_percent,
        phishing_percent=phishing_percent,
        recent_scans=recent_scans
    )

if __name__ == "__main__":
    app.run(debug=True, port=2344)
