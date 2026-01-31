import discord
from discord.ext import commands
from pymongo import MongoClient
import os

# DATELE TALE CONFIGURATE
MONGO_URL = "mongodb+srv://intdsaaaa7_db_user:Ion3inica4@cluster0.lhgjwzl.mongodb.net/?appName=Cluster0"
# Notă: Dacă Groq Key-ul nu e valid, botul doar va loga eroarea fără să se oprească
GROQ_API_KEY = "MTQ2NzE0OTMzNTgyODM2OTQ5MA.GH-8HJ.PqOQAtYbO9bRM3xfHh0JC6CKeipjnHs7rxmDig"

# Conexiune MongoDB
client_mongo = MongoClient(MONGO_URL)
db = client_mongo['synapse_db']

intents = discord.Intents.all()
bot = commands.Bot(command_prefix=".", intents=intents)

@bot.event
async def on_ready():
    print(f'✅ BOT ONLINE: {bot.user}')
    print(f'✅ CONECTAT LA MONGODB: Cluster0')

@bot.event
async def on_message(message):
    if message.author.bot: return

    # Actualizăm punctele serverului în baza de date
    db.servers.update_one(
        {"id": str(message.guild.id)},
        {"$set": {"name": message.guild.name}, "$inc": {"points": 1}},
        upsert=True
    )

    # Logăm activitatea utilizatorului pentru site
    db.users.update_one(
        {"id": str(message.author.id)},
        {"$set": {"username": message.author.name, "last_login": "Activ"}},
        upsert=True
    )

    await bot.process_commands(message)

@bot.command()
async def stats(ctx):
    server_data = db.servers.find_one({"id": str(ctx.guild.id)})
    points = server_data['points'] if server_data else 0
    await ctx.send(f"📊 Serverul **{ctx.guild.name}** are {points} puncte în sistemul Synapse!")

def run_bot(token):
    bot.run(token)