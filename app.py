from flask_socketio import SocketIO, emit
from flask import Flask, render_template
app = Flask(__name__)
socketio = SocketIO(app)
@app.route("/")
def index():
    return render_template("index.html")
@socketio.on("nachricht")    
def handle_nachricht(data):
    emit("nachricht",data, broadcast=True)







if __name__ == "__main__":
    app.run(debug=True, port=5000)
