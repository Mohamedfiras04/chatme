import secrets
import os
import requests
from flask_socketio import SocketIO, emit, join_room
from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)
socketio = SocketIO(app)

URL = "https://chat.kiconnect.nrw/api/v1/chat/completions"

history = {}   # room -> Liste von Nachrichten  (NEU)

def translate(text, source_Language, target_Language):
    prompt = f"Übersetze aus {source_Language} ins {target_Language}. Gib NUR die Übersetzung zurück: \n\n{text}"
    try:
        response = requests.post(
            URL,
            headers={"Authorization": "Bearer " + os.environ.get("KICONNECT_KEYS")},
            json={
                "model": "OpenAI GPT OSS 120B",
                "messages": [{"role": "user", "content": prompt}]
            }
        )
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"Error occurred while translating: {e}")
        return text

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/create")
def create():
    code = secrets.token_hex(6)
    return redirect(url_for("room", code=code))

@app.route("/room/<code>")
def room(code):
    return render_template("chat.html", code=code)

@socketio.on("join_room")
def handle_join_room(data):
    room = data["room"]
    join_room(room)
    for msg in history.get(room, []):         
        emit("nachricht", msg)

@socketio.on("nachricht")
def handle_nachricht(data):
    history.setdefault(data["room"], []).append(data)     
    emit("nachricht", data, room=data["room"], include_self=False)

@socketio.on("ubersetze")
def handle_ubersetze(data):
    translated_text = translate(data["text"], data["sprache"], data["zielSprache"])
    emit("nachricht", {"text": translated_text, "sprache": data["zielSprache"], "name": data.get("name", "")})

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", debug=True, port=5000, allow_unsafe_werkzeug=True)