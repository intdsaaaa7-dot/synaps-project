import os
from flask import Flask, render_template, redirect, url_for
from flask_discord import DiscordOAuth2Session, Unauthorized
from pymongo import MongoClient

app = Flask(__name__)

# --- CONFIGURARE DISCORD ---
app.secret_key = b"synapse_secret_key_777" # Cheie pentru sesiuni sigure
app.config["DISCORD_CLIENT_ID"] = os.environ.get('DISCORD_CLIENT_ID')
app.config["DISCORD_CLIENT_SECRET"] = os.environ.get('DISCORD_CLIENT_SECRET')
app.config["DISCORD_REDIRECT_URI"] = "https://synaps-project.onrender.com/callback"

discord = DiscordOAuth2Session(app)

# --- CONFIGURARE MONGO ---
MONGO_URL = os.environ.get('MONGO_URL')
client = MongoClient(MONGO_URL)
db = client['DiscordBot']
users_collection = db['users']

@app.route("/")
def portal():
    # Încercăm să luăm datele din DB pentru tabel
    try:
        top_users = list(users_collection.find().sort("points", -1).limit(10))
    except:
        top_users = []
    
    # Verificăm dacă cineva este logat
    user_data = None
    is_paul = False
    
    if discord.authorized:
        user_data = discord.fetch_user()
        # Verificăm dacă ești TU (Paul)
        if str(user_data.id) == "1227305972062486640":
            is_paul = True

    return render_template("portal.html", users=top_users, logged_in_user=user_data, is_admin=is_paul)

@app.route("/login")
def login():
    return discord.create_session()

@app.route("/callback")
def callback():
    discord.callback()
    return redirect(url_for("portal"))

@app.route("/logout")
def logout():
    discord.revoke()
    return redirect(url_for("portal"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
