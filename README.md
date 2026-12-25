# 🌐 Polyglot

**A real-time chat that translates every message into each person's own language.**

Two or more people in different countries can chat naturally — everyone writes in their own language and reads every message in theirs. Powered by a Large Language Model for on-the-fly translation.

---

## ✨ Features

- 💬 **Real-time chat** over WebSockets (Flask-SocketIO)
- 🌍 **Live per-user translation** — each person picks their language; messages are translated into the *recipient's* language on the fly
- 🚪 **Rooms** — create a room (get a code) or join one with a code
- 🏷️ **Names** — each message shows who sent it (WhatsApp-style, own messages on the right)
- ⚡ **Smart translation** — only translates when the languages actually differ (saves API calls)
- 🕓 **Message history** — messages stay after a page refresh (per room, while the server runs)
- 🎨 **Animated UI** — greetings in 18 languages floating in the background

---

## 🧠 How it works

1. A user opens a room — the browser connects via a WebSocket (`socket = io()`).
2. When they send a message, it carries their **own language**.
3. The server relays it to the other people in the room.
4. Each recipient's browser checks: *is this my language?*
   - **Yes** → show it directly.
   - **No** → ask the server to translate it into *my* language.
5. The server calls the LLM API and sends the translated text back.

This *receiver-driven* approach scales to any number of people and languages, and only translates when needed.

---

## 🛠️ Tech stack

- **Backend:** Python, Flask, Flask-SocketIO, eventlet
- **Translation:** KIConnect (Campus AI) — an OpenAI-compatible Chat Completions API
- **Frontend:** HTML, CSS, vanilla JavaScript, Socket.IO client
- **Deployment:** AWS EC2 (Ubuntu) + systemd

---

## 🚀 Getting started (local)

```bash
# 1. Install dependencies
pip install flask flask-socketio requests eventlet

# 2. Set your translation API key
export KICONNECT_KEYS="your-api-key"      # Linux / macOS
# setx KICONNECT_KEYS "your-api-key"      # Windows (then restart the terminal)

# 3. Run
python app.py
```

Open <http://localhost:5000> — create a room, share the code, and start chatting!

---

## ☁️ Deployment (AWS EC2)

The app runs as a `systemd` service so it stays online after you disconnect:

```ini
# /etc/systemd/system/polyglot.service
[Unit]
Description=Polyglot Chat
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu
Environment=KICONNECT_KEYS=your-api-key
ExecStart=/usr/bin/python3 /home/ubuntu/app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable polyglot
sudo systemctl start polyglot
```

> Remember to open **port 5000** in the EC2 security group.

---

## 🔑 Environment variables

| Variable | Description |
|---|---|
| `KICONNECT_KEYS` | Your Campus AI (KIConnect) API key — **never commit it!** |

---

## 📁 Project structure

```
.
├── app.py                # Flask + Socket.IO server (rooms, translation, history)
└── templates/
    ├── index.html        # Landing page (name + create/join room)
    └── chat.html         # Chat room (messages + language selector)
```

---

## 👤 Author

**Mohamed Firas Charfeddine** · *M.F.C*

---

*Built as a learning project exploring real-time communication, WebSockets, and LLM integration.*
