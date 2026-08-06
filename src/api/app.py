from flask import send_file
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import tempfile

from flask import Flask, jsonify, render_template
import sqlite3

app = Flask(__name__, template_folder="../templates")


@app.route("/")
def home():
    return render_template("home.html")



@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/copilot")
def copilot():
    return render_template("ai.html")

    
@app.route("/device/<device_id>")
def device_history(device_id):

    connection = sqlite3.connect("data/telemetry.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM telemetry
        WHERE device_id = ?
        ORDER BY time DESC
        LIMIT 20
    """, (device_id,))

    rows = cursor.fetchall()

    connection.close()

    return render_template(
        "device.html",
        rows=rows,
        device_id=device_id
    )
    
@app.route("/device-data/<device_id>")
def device_data(device_id):

    connection = sqlite3.connect("data/telemetry.db")
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM telemetry
        WHERE device_id = ?
        ORDER BY rowid DESC
        LIMIT 20
    """, (device_id,))

    rows = cursor.fetchall()

    connection.close()

    return jsonify([dict(row) for row in rows])   
from src.ai.gemini import ask_gemini


from flask import request

@app.route("/ask-ai", methods=["POST"])
def ask_ai():

    connection = sqlite3.connect("data/telemetry.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM telemetry
        ORDER BY rowid DESC
        LIMIT 10
    """)

    rows = cursor.fetchall()

    connection.close()

    telemetry = ""

    for row in rows:

        telemetry += f"""
Time: {row[0]}
Device ID: {row[1]}
Device Name: {row[2]}
Temperature: {row[3]} °C
Voltage: {row[4]} V
Current: {row[5]} A
Battery: {row[6]} %
Status: {row[7]}
Prediction: {row[8]}

"""

    user_question = request.json["question"]

    prompt = f"""
You are Industrial IoT Copilot, an AI assistant for factory engineers and maintenance teams.

Your personality:
- Professional but friendly.
- Speak naturally, like ChatGPT.
- Do NOT sound robotic or repetitive.
- Avoid saying "I am an AI..." unless the user specifically asks.
- Keep greetings short.
- Use Markdown headings and bullet points when they improve readability.
- Do not always generate long reports. Match the length of the user's question.

Latest Telemetry:

{telemetry}

Operator Question:

{user_question}

Instructions:

1. If the user greets you (Hi, Hello, Good Morning, etc.), respond naturally in 1–3 sentences.
2. If the user asks general Industrial IoT questions, answer using your knowledge.
3. If the user asks about devices, maintenance, alarms, predictions, voltage, temperature, battery, current, or system health, use the telemetry above.
4. If telemetry is insufficient, clearly state that more data is needed.
5. Give practical engineering recommendations when appropriate.
6. Never invent telemetry values that are not present.
7. Be concise unless the user requests a detailed explanation.
""" 


    answer = ask_gemini(prompt)

    return {
        "answer": answer
    }
    
@app.route("/download-report")
def download_report():

    connection = sqlite3.connect("data/telemetry.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM telemetry
        ORDER BY rowid DESC
        LIMIT 10
    """)

    rows = cursor.fetchall()
    connection.close()

    telemetry = ""

    for row in rows:
        telemetry += f"""
Time: {row[0]}
Device: {row[2]}
Temperature: {row[3]} °C
Voltage: {row[4]} V
Current: {row[5]} A
Battery: {row[6]} %
Status: {row[7]}
Prediction: {row[8]}

"""

    prompt = f"""
You are an Industrial IoT Maintenance Engineer.

Create a professional maintenance report based on this telemetry.

Telemetry:
{telemetry}
"""

    answer = ask_gemini(prompt)

    styles = getSampleStyleSheet()
    pdf = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")

    doc = SimpleDocTemplate(pdf.name)

    story = []

    story.append(Paragraph("<b>Industrial IoT AI Maintenance Report</b>", styles["Heading1"]))
    story.append(Paragraph("<br/>", styles["Normal"]))
    story.append(Paragraph(answer.replace("\n", "<br/>"), styles["BodyText"]))

    doc.build(story)

    return send_file(
        pdf.name,
        as_attachment=True,
        download_name="Industrial_IoT_AI_Report.pdf"
    )
@app.route("/devices")
def devices():

    connection = sqlite3.connect("data/telemetry.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM telemetry
        WHERE rowid IN (
            SELECT MAX(rowid)
            FROM telemetry
            GROUP BY device_id
        )
        ORDER BY device_id
    """)

    devices = cursor.fetchall()

    connection.close()

    return render_template("devices.html", devices=devices)
@app.route("/api/devices")
def devices_api():

    connection = sqlite3.connect("data/telemetry.db")
    cursor = connection.cursor()

    device_ids = ["M001", "M002", "M003"]

    data = []

    for device_id in device_ids:

        cursor.execute("""
            SELECT *
            FROM telemetry
            WHERE device_id = ?
            ORDER BY rowid DESC
            LIMIT 1
        """, (device_id,))

        row = cursor.fetchone()

        if row:
            data.append({
                "time": row[0],
                "device_id": row[1],
                "device_name": row[2],
                "temperature": row[3],
                "voltage": row[4],
                "current": row[5],
                "battery": row[6],
                "status": row[7],
                "prediction": row[8]
            })

    connection.close()

    return jsonify(data)
@app.route("/api/notifications")
def notifications():

    connection = sqlite3.connect("data/telemetry.db")
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM telemetry
        WHERE rowid IN (
            SELECT MAX(rowid)
            FROM telemetry
            GROUP BY device_id
        )
        AND status = 'Critical'
        ORDER BY rowid DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    app.run(debug=True)    