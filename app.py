import secrets

from flask_socketio import SocketIO, emit, join_room
from flask import Flask, render_template ,redirect, url_for
app = Flask(__name__)
socketio = SocketIO(app)
@app.route("/")
def index():
    return render_template("index.html")
@app.route("/create")
def create():
    code= secrets.token_hex(6)
    return redirect(url_for("room", code=code))
@app.route("/room/<code>")
def room(code):
    return render_template("chat.html",code=code)
@socketio.on("nachricht")    
def handle_nachricht(data):
    emit("nachricht",data,room=data["room"],brodcast=True )
@socketio.on("join_room")
def handle_join_room(data):
    room=data["room"]
    join_room(room)







if __name__ == "__main__":
    socketio.run(app, debug=True, port=5000, allow_unsafe_werkzeug=True)
