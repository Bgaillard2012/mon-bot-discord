import discord

# ============================================================
#  CONFIGURATION — remplacez le token par le vôtre
# ============================================================
import os
TOKEN = os.environ.get("TOKEN")         # <-- collez votre token ici
# ============================================================

intents = discord.Intents.default()
intents.message_content = True     # nécessaire pour lire les messages

client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"✅ Bot connecté en tant que {client.user}")


@client.event
async def on_message(message):
    # Ignorer les messages du bot lui-même
    if message.author == client.user:
        return

    # Détecter "HI" (insensible à la casse)
    if message.content.strip().upper() == "HI":
        username = message.author.display_name
        await message.channel.send(f"Hi {username}! Welcome to the server 👋")


client.run(TOKEN)
