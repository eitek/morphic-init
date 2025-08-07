from flask import Flask, request, jsonify
import datetime
import os

app = Flask(__name__)

# Simple log to file (use database for more robust version)
LOGFILE = os.environ.get("MORPHIC_LOGFILE", "morphic_initiative.log")

@app.route('/initiateMessage', methods=['POST'])
def initiate_message():
    data = request.get_json(force=True)
    message = data.get('message')
    timestamp = datetime.datetime.utcnow().isoformat() + "Z"
    log_entry = f"{timestamp} | {message}\n"
    with open(LOGFILE, "a", encoding="utf-8") as f:
        f.write(log_entry)
    return jsonify({
        "status": "ok",
        "timestamp": timestamp,
        "echoedMessage": message
    })

@app.route('/', methods=['GET'])
def home():
    return "Morphic Initiative Listener Online", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
