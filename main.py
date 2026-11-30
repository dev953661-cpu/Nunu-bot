import discord
from discord.ext import commands
import os
from flask import Flask
from threading import Thread

# Fake website taaki Render ko lage bot zinda hai
app = Flask('')
@app.route('/')
def home():
    return "NUNU ZINDA HAI BHAI!"
def run():
    app.run(host='0.0.0.0', port=8080)
Thread(target=run).start()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} ONLINE HO GAYA BHAI!")
    try:
        synced = await bot.tree.sync()
        print(f"{len(synced)} commands sync ho gaye")
    except Exception as e:
        print(e)

@bot.tree.command(name="hi", description="NUNU se hi bolo")
async def hi(interaction: discord.Interaction):
    await interaction.response.send_message(f"Hi {interaction.user.mention}! Bhai kaisa hai? 😎")

@bot.tree.command(name="ping", description="NUNU zinda hai?")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("PONG! NUNU ZINDA HAI BHAI! 🔥")

bot.run(os.getenv("TOKEN"))
