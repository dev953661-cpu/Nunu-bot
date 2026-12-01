import discord
from discord.ext import commands
import os
import random
import time
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is Alive!")
    def log_message(self, *a):
        pass

def run_web():
    HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 8080))), H).serve_forever()
threading.Thread(target=run_web, daemon=True).start()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

xp_data = {}
warn_data = {}
coins_data = {}
last_daily = {}
last_msg_time = {}

def get_level(xp):
    level = 1
    total_needed = 0
    while True:
        need = 100 * level
        if xp < total_needed + need:
            return level, total_needed + need
        total_needed += need
        level += 1

AI_REPLIES = [
    "Yeah bro, tell me! What is going on? 🔪😂",
    "Bro, I am right here, what are you doing?",
    "Hey bro! You are here, now the fun starts! 🔥",
    "Say it bro, NUNU is here!",
    "Bro, today you are looking in full form! 😎",
    "Yeah bro, I am listening, what do you need?",
    "Bro, do one thing - type !daily and take free coins! 💰",
    "Bro, you are so active, check !rank, your Level must have increased! 🏆",
]

@bot.event
async def on_ready():
    print(f"NUNU IS ONLINE! {bot.user}")
    await bot.change_presence(activity=discord.Game(name="!help_nunu | !daily for Coins!"))

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    if message.guild is None:
        await bot.process_commands(message)
        return
    msg = message.content.lower()
    if "nunu" in msg and not msg.startswith("!"):
        if "how are you" in msg or "how r u" in msg or "kaisa hai" in msg:
            await message.channel.send(f"{message.author.mention} Bro, I am fully awesome! What about you? 🔥")
            return
        if "hello" in msg or "hi" in msg or "hey" in msg:
            await message.channel.send(f"{message.author.mention} Hello bro! How are you? 😎")
            return
        if "love" in msg:
            await message.channel.send(f"{message.author.mention} Bro, leave love, take !daily and earn money! 💰😂")
            return
        if "bye" in msg or "good night" in msg or "goodnight" in msg:
            await message.channel.send(f"{message.author.mention} Good Night bro! See you tomorrow! 🌙🔪")
            return
        if "roast" in msg:
            await message.channel.send(f"{message.author.mention} Want a roast? Type `!roast @user` and see the fun! 🔥")
            return
        await message.channel.send(random.choice(AI_REPLIES))
        return
    uid = message.author.id
    now = time.time()
    if uid not in last_msg_time or now - last_msg_time[uid] >= 5:
        last_msg_time[uid] = now
        old_xp = xp_data.get(uid, 0)
        old_level, _ = get_level(old_xp)
        new_xp = old_xp + random.randint(5, 15)
        xp_data[uid] = new_xp
        new_level, _ = get_level(new_xp)
        if new_level > old_level:
            try:
                await message.channel.send(f"🎉 **LEVEL UP!** {message.author.mention} has reached **Level {new_level}**! 🔥")
            except:
                pass
    await bot.process_commands(message)

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}! NUNU🔪 is here!")

@bot.command()
async def joke(ctx):
    jokes = ["Why did the chicken cross the road? To escape NUNU🔪!", "Why do programmers prefer dark mode? Because light attracts bugs!", "I told my computer I needed a break, now it keeps sending me KitKat ads!", "Why did the bot go to school? To improve its byte-size brain!"]
    await ctx.send(random.choice(jokes))

@bot.command()
async def meme(ctx):
    await ctx.send(random.choice(["https://i.imgflip.com/4t0m5.jpg", "https://i.imgflip.com/1bij.jpg", "https://i.imgflip.com/30b1gx.jpg"]))

@bot.command()
async def roast(ctx, member: discord.Member = None):
    if member is None:
        await ctx.send("Who should I roast? `!roast @user`")
        return
    await ctx.send(random.choice([f"{member.mention} Your brain is so slow, even Google hangs 😂", f"{member.mention} Even WiFi disconnects after seeing you 😂", f"{member.mention} You are so boring, people fall asleep seeing your story 😂"]))

@bot.command()
async def warn(ctx, member: discord.Member = None, *, reason="No reason"):
    if member is None:
        await ctx.send("Who should I warn? `!warn @user reason`")
        return
    warn_data[member.id] = warn_data.get(member.id, 0) + 1
    await ctx.send(f"⚠️ {member.mention} got a Warn! Reason: {reason} | Total: {warn_data[member.id]}")

@bot.command()
async def warns(ctx, member: discord.Member = None):
    target = member or ctx.author
    await ctx.send(f"{target.mention} Total Warns: {warn_data.get(target.id, 0)}")

@bot.command()
async def rank(ctx, member: discord.Member = None):
    target = member or ctx.author
    xp = xp_data.get(target.id, 0)
    level, next_need = get_level(xp)
    embed = discord.Embed(title=f"🏆 {target.display_name}'s Rank", color=discord.Color.gold())
    embed.add_field(name="Level", value=f"{level}", inline=True)
    embed.add_field(name="XP", value=f"{xp} / {next_need}", inline=True)
    embed.add_field(name="Next Level", value=f"{next_need - xp} XP remaining", inline=False)
    embed.set_thumbnail(url=target.display_avatar.url)
    await ctx.send(embed=embed)

@bot.command()
async def leaderboard(ctx):
    if not xp_data:
        await ctx.send("No one has XP yet! Start chatting!")
        return
    sorted_users = sorted(xp_data.items(), key=lambda x: x[1], reverse=True)[:10]
    text = "**🏆 LEADERBOARD - TOP 10**\n\n"
    for i, (uid, xp) in enumerate(sorted_users, 1):
        member = ctx.guild.get_member(uid)
        name = member.display_name if member else f"User {uid}"
        level, _ = get_level(xp)
        text += f"{i}. **{name}** - Level {level} | {xp} XP\n"
    await ctx.send(text)

@bot.command()
async def daily(ctx):
    uid = ctx.author.id
    now = time.time()
    if uid in last_daily and now - last_daily[uid] < 86400:
        left = int((86400 - (now - last_daily[uid])) // 3600)
        await ctx.send(f"{ctx.author.mention} You already claimed your Daily today! Come again in {left} hours! ⏳")
        return
    last_daily[uid] = now
    amount = 500
    coins_data[uid] = coins_data.get(uid, 0) + amount
    await ctx.send(f"🎁 **DAILY REWARD!** {ctx.author.mention} got **{amount} Coins**! Total: {coins_data[uid]} 💰")

@bot.command()
async def balance(ctx, member: discord.Member = None):
    target = member or ctx.author
    coins = coins_data.get(target.id, 0)
    await ctx.send(f"💰 {target.mention} has **{coins} Coins**!")

@bot.command()
async def bal(ctx, member: discord.Member = None):
    target = member or ctx.author
    coins = coins_data.get(target.id, 0)
    await ctx.send(f"💰 {target.mention} has **{coins} Coins**!")

@bot.command()
async def gamble(ctx, amount: int = 0):
    uid = ctx.author.id
    coins = coins_data.get(uid, 0)
    if amount <= 0:
        await ctx.send("How much will you bet? `!gamble 100`")
        return
    if amount > coins:
        await ctx.send(f"Bro, you only have {coins} Coins! Take !daily first!")
        return
    if random.choice([True, False]):
        coins_data[uid] = coins + amount
        await ctx.send(f"🎉 **YOU WON!** {ctx.author.mention} got +{amount} Coins! Total: {coins_data[uid]} 💰")
    else:
        coins_data[uid] = coins - amount
        await ctx.send(f"😢 **YOU LOST!** {ctx.author.mention} lost -{amount} Coins! Remaining: {coins_data[uid]} 💔")

@bot.command()
async def shop(ctx):
    embed = discord.Embed(title="🛒 NUNU SHOP", description="Buy with Coins!", color=discord.Color.green())
    embed.add_field(name="👑 VIP - 5000 Coins", value="`!buy vip` - VIP Role", inline=False)
    embed.add_field(name="🔥 LEGEND - 10000 Coins", value="`!buy legend` - LEGEND Role", inline=False)
    embed.add_field(name="💎 KING - 20000 Coins", value="`!buy king` - KING Role", inline=False)
    await ctx.send(embed=embed)

@bot.command()
async def buy(ctx, item: str = ""):
    item = item.lower()
    prices = {"vip": 5000, "legend": 10000, "king": 20000}
    if item not in prices:
        await ctx.send("Check `!shop` first, then type `!buy vip` / `!buy legend` / `!buy king`!")
        return
    uid = ctx.author.id
    coins = coins_data.get(uid, 0)
    price = prices[item]
    if coins < price:
        await ctx.send(f"Bro, you have {coins}, you need {price} for {item.upper()}! Do !daily!")
        return
    coins_data[uid] = coins - price
    role = discord.utils.get(ctx.guild.roles, name=item.upper())
    if role:
        try:
            await ctx.author.add_roles(role)
        except:
            pass
    await ctx.send(f"🎉 **{ctx.author.mention} bought {item.upper()}!** Remaining: {coins_data[uid]} Coins 💰")

@bot.command()
async def help_nunu(ctx):
    embed = discord.Embed(title="🔪 NUNU BOT - HELP", description="All Commands!", color=discord.Color.red())
    embed.add_field(name="🎉 Fun", value="!hello\n!joke\n!meme\n!roast @user", inline=True)
    embed.add_field(name="💰 Economy", value="!daily\n!balance\n!gamble 100\n!shop\n!buy vip", inline=True)
    embed.add_field(name="🏆 Level", value="!rank\n!leaderboard", inline=True)
    embed.add_field(name="🛡️ Mod", value="!warn @user\n!warns @user", inline=True)
    embed.add_field(name="🤖 AI Chat", value="Just type `nunu` in chat, Bot will reply!", inline=False)
    await ctx.send(embed=embed)

bot.run(os.environ.get("TOKEN"))
