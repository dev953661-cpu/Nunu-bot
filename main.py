import discord
from discord.ext import commands
import os
import random
import asyncio
from datetime import timedelta
from flask import Flask
from threading import Thread
import time

# --- Keep Alive ---
app = Flask('')
@app.route('/')
def home():
    return "NUNU🔪 IS ONLINE!"
def run():
    app.run(host='0.0.0.0', port=8080)
def keep_alive():
    t = Thread(target=run)
    t.start()

# --- Bot Setup ---
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True
bot = commands.Bot(command_prefix='!', intents=intents)

warnings_db = {}

# --- LEVEL SYSTEM DATABASE ---
xp_db = {}  # user_id : xp
level_db = {} # user_id : level
last_msg_time = {} # user_id : time (anti-spam)

def get_level(xp):
    level = 1
    total_needed = 0
    while True:
        need = 100 * level
        if xp < total_needed + need:
            return level, total_needed + need
        total_needed += need
        level += 1
