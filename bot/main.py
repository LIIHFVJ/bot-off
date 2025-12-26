import discord
import os
import asyncio
from dotenv import load_dotenv
from bot.utils.database import init_db

load_dotenv()

TOKEN = os.getenv("TOKEN")

if not TOKEN:
    print("Error: TOKEN not found in .env file.")
    exit(1)

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.voice_states = True

bot = discord.Bot(intents=intents)

# List of extensions (cogs) to load
EXTENSIONS = [
    "bot.cogs.dashboard",
    "bot.cogs.moderation",
    "bot.cogs.welcome",
    "bot.cogs.tickets",
    "bot.cogs.music",
    "bot.cogs.games"
]

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    print("------")
    
    # Initialize Database
    await init_db()
    print("Database initialized.")

    # Set Activity
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="over the server"))

# Load Cogs
for extension in EXTENSIONS:
    try:
        bot.load_extension(extension)
        print(f"Loaded extension: {extension}")
    except Exception as e:
        print(f"Failed to load extension {extension}: {e}")

if __name__ == "__main__":
    bot.run(TOKEN)
