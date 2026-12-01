import discord
from discord.ext import commands
import os
import random
import asyncio
from datetime import timedelta
from flask import Flask
from threading import Thread

# --- Keep Alive for Hosting (Replit / Railway) ---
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

# --- Warn System ---
warnings_db = {}

@bot.event
async def on_ready():
    print(f'{bot.user} IS ONLINE!')
    await bot.change_presence(activity=discord.Game(name="!help | NUNU🔪"))

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name='general')
    if channel is None and len(member.guild.text_channels) > 0:
        channel = member.guild.text_channels[0]
    if channel:
        await channel.send(f"Welcome {member.mention}! Stay away from the knife! 🔪😂")

# ================= MODERATION =================

@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="No reason provided"):
    await member.kick(reason=reason)
    await ctx.send(f"🔪 {member.mention} has been kicked! Reason: {reason}")

@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="No reason provided"):
    await member.ban(reason=reason)
    await ctx.send(f"🔪 {member.mention} has been banned! Reason: {reason}")

@bot.command()
@commands.has_permissions(ban_members=True)
async def unban(ctx, *, member_name):
    banned_users = await ctx.guild.bans()
    for ban_entry in banned_users:
        user = ban_entry.user
        if user.name == member_name:
            await ctx.guild.unban(user)
            await ctx.send(f"✅ {user.mention} has been unbanned!")
            return
    await ctx.send("User not found in ban list.")

@bot.command()
@commands.has_permissions(moderate_members=True)
async def mute(ctx, member: discord.Member, minutes: int = 10):
    await member.timeout(timedelta(minutes=minutes))
    await ctx.send(f"🔇 {member.mention} muted for {minutes} minutes!")

@bot.command()
@commands.has_permissions(moderate_members=True)
async def unmute(ctx, member: discord.Member):
    await member.timeout(timedelta(minutes=0))
    await ctx.send(f"🔊 {member.mention} has been unmuted!")

@bot.command()
@commands.has_permissions(manage_messages=True)
async def warn(ctx, member: discord.Member, *, reason="No reason"):
    user_id = member.id
    warnings_db[user_id] = warnings_db.get(user_id, 0) + 1
    await ctx.send(f"⚠️ {member.mention} warned! Reason: {reason} | Total Warns: {warnings_db[user_id]}")

@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int = 5):
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"🧹 Cleared {amount} messages!", delete_after=3)

# ================= FUN TALKING =================

@bot.command()
async def hello(ctx):
    replies = ["Hello bro! NUNU🔪 is here!", "Yo! What's up?", "Hey! Stay away from my knife! 🔪😂"]
    await ctx.send(random.choice(replies))

@bot.command()
async def roast(ctx, member: discord.Member = None):
    target = member.mention if member else ctx.author.mention
    roasts = [
        f"{target} your brain is like my knife, small and sharp but useless!",
        f"{target} you are so slow, even my cat walks faster than you!",
        f"{target} if laziness was a job, you would be the CEO!",
        f"{target} your WiFi is faster than your brain!"
    ]
    await ctx.send(random.choice(roasts))

@bot.command()
async def joke(ctx):
    jokes = [
        "Why did the chicken cross the road? To escape NUNU🔪!",
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "I told my computer I needed a break, now it won't stop sending me KitKat ads!",
        "Why did the bot go to school? To improve its byte-size brain!"
    ]
    await ctx.send(random.choice(jokes))

@bot.command()
async def meme(ctx):
    await ctx.send("😂 Meme coming soon! For now take this knife: 🔪")

@bot.command()
async def help_nunu(ctx):
    embed = discord.Embed(title="NUNU🔪 Commands", color=discord.Color.red())
    embed.add_field(name="Moderation", value="`!kick !ban !unban !mute !unmute !warn !clear`", inline=False)
    embed.add_field(name="Fun", value="`!hello !roast @user !joke !meme`", inline=False)
    embed.add_field(name="Info", value="`!help_nunu`", inline=False)
    await ctx.send(embed=embed)

# --- Error Handling ---
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ You don't have permission to use this command!")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("❌ Missing argument! Check command usage.")
    elif isinstance(error, commands.CommandNotFound):
        pass
    else:
        print(f"Error: {error}")

# --- Run Bot ---
keep_alive()
TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    TOKEN = os.getenv("TOKEN")
bot.run(TOKEN)
