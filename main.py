import os
import threading
from flask import Flask, render_template, session, jsonify
from bot import run_bot, db
from datetime import datetime

app = Flask(__name__)
app.secret_key = "paul_super_architect_key"

# CONFIGURAȚIILE TALE
TOKEN_BOT = "DISCORD_TOKEN"
PAUL_ID = "1227305972062486640"
chat_locked = False

@app.route('/')
def index():
    try:
        # Preluăm datele din MongoDB pentru pagină
        top_servers = list(db.servers.find().sort("points", -1).limit(10))
        recent_users = list(db.users.find().limit(12))
    except Exception as e:
        print(f"Eroare DB: {e}")
        top_servers = []
        recent_users = []

    return render_template('portal.html', 
                           is_owner=True, # Setat True pentru testare
                           name="PAUL CASTELLANO",
                           top_servers=top_servers,
                           recent_users=recent_users,
                           chat_locked=chat_locked)

@app.route('/api/toggle_chat', methods=['POST'])
def toggle_chat():
    global chat_locked
    chat_locked = not chat_locked
    return jsonify({"locked": chat_locked})

if __name__ == "__main__":
    # Pornim Botul într-un fir de execuție separat
    threading.Thread(target=lambda: run_bot(TOKEN_BOT)).start()
    
    # Pornim Site-ul
    port = int(os.environ.get("PORT", 10000))
    print(f"🚀 Site-ul se deschide la: http://localhost:{port}")
    app.run(host='0.0.0.0', port=port)