"""
Flask web UI - preview and manually trigger the newsletter.
Run:  python app.py
Then open http://localhost:5000
"""

from flask import Flask, render_template_string, redirect, url_for, send_from_directory
import os
import glob
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

INDEX_HTML = """
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Drone Newsletter Dashboard</title>
  <style>
    body { font-family: sans-serif; max-width: 800px; margin: 40px auto; padding: 0 20px; }
    h1 { color: #1a1a2e; }
    .btn { display:inline-block; padding:10px 20px; background:#0066cc; color:#fff;
           text-decoration:none; border-radius:4px; margin:6px 4px; border:none; cursor:pointer; font-size:14px; }
    .btn.red { background:#cc2200; }
    .list { list-style:none; padding:0; }
    .list li { padding:8px 0; border-bottom:1px solid #eee; }
    .list a { color:#0066cc; text-decoration:none; }
    .status { padding:10px; border-radius:4px; margin:10px 0; }
    .ok  { background:#d4edda; color:#155724; }
    .err { background:#f8d7da; color:#721c24; }
  </style>
</head>
<body>
  <h1>Autonomous Drone Newsletter</h1>
  {% if message %}
    <div class="status {{ 'ok' if success else 'err' }}">{{ message }}</div>
  {% endif %}
  <p>
    <a class="btn" href="/run">Run Now (no email)</a>
    <a class="btn" href="/run?send=true">Run & Send Email</a>
  </p>
  <h2>Past Newsletters</h2>
  <ul class="list">
    {% for f in files %}
      <li><a href="/output/{{ f }}" target="_blank">{{ f }}</a></li>
    {% else %}
      <li>No newsletters generated yet.</li>
    {% endfor %}
  </ul>
</body>
</html>
"""


@app.route("/")
def index():
    files = sorted(
        [os.path.basename(f) for f in glob.glob("output/newsletter_*.html")],
        reverse=True
    )
    return render_template_string(INDEX_HTML, files=files, message=None, success=True)


@app.route("/run")
def run(send=False):
    from flask import request
    send_email = request.args.get("send", "false").lower() == "true"
    try:
        from scraper import collect_all
        from generator import generate_newsletter, save_newsletter
        from sender import send_newsletter

        data = collect_all()
        html = generate_newsletter(data)
        path = save_newsletter(html)
        msg = f"Newsletter generated: {path}"
        success = True

        if send_email:
            ok = send_newsletter(html)
            msg += " | Email " + ("sent successfully." if ok else "FAILED - check logs.")
            success = ok
    except Exception as e:
        msg = f"Error: {e}"
        success = False

    files = sorted(
        [os.path.basename(f) for f in glob.glob("output/newsletter_*.html")],
        reverse=True
    )
    return render_template_string(INDEX_HTML, files=files, message=msg, success=success)


@app.route("/output/<path:filename>")
def serve_output(filename):
    return send_from_directory("output", filename)


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(debug=True, port=port)
