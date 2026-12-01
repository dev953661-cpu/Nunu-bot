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
warn_data = {}  # uid -> count
warn_reasons = {} # uid -> list of reasons
coins_data = {}
last_daily = {}
last_work = {}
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

def add_coins(uid, amount):
    coins_data[uid] = coins_data.get(uid, 0) + amount
    return coins_data[uid]

# === PASTE YOUR OLD 100+ AI_REPLIES, JOKES, ROASTS, MEMES HERE - SAME AS BEFORE ===
AI_REPLIES = ["Yeah bro, tell me! What is going on? 🔪😂","Bro, I am right here, what are you doing?","Hey bro! You are here, now the fun starts! 🔥","Say it bro, NUNU is here!","Bro, today you are looking in full form! 😎","Bro, try !work, you will earn coins! 💰","Bro, are you bored? Try !slots 100! 🎰","Bro, you are legend!","Bro, I missed you!","Bro, let's do some fun!","Bro, you are my best friend!","Bro, don't be sad, I am here!","Bro, smile please! 😊","Bro, you are the king of this server!","Bro, NUNU is the best!","Bro, let's win together!","Bro, we are unstoppable! 🔥","Bro, chat more, Level will increase!"]
JOKES = ["Why did the chicken cross the road? To escape NUNU🔪!","Why do programmers prefer dark mode? Because light attracts bugs!","Why is money called dough? Because we all knead it! 😂","What do you call a fish without eyes? A fsh!","Why did the math book look sad? It had too many problems!"]
ROASTS = ["Your brain is so slow, even Google hangs 😂","Even WiFi disconnects after seeing you 😂","You are so boring, people fall asleep seeing your story 😂","Your jokes are so bad, even my code laughs at them 😂","You are so lazy, even your shadow sleeps 😂"]
MEMES = ["https://i.imgflip.com/4t0m5.jpg","https://i.imgflip.com/1bij.jpg","https://i.imgflip.com/30b1gx.jpg"]

# ============ WELCOME NEW MEMBERS ============
@bot.event
async def on_member_join(member):
    # Welcome in server channel
    channel = member.guild.system_channel
    if channel is None:
        for ch in member.guild.text_channels:
            if ch.permissions_for(member.guild.me).send_messages:
                channel = ch
                break
    if channel:
        embed = discord.Embed(title=f"🎉 WELCOME {member.display_name}!", description=f"{member.mention} welcome to **{member.guild.name}** bro! 🔥\n\nAb masti shuru karo!\n`!daily` likh ke free coins le!\n`!help_nunu` likh ke saare commands dekh!", color=discord.Color.green())
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.set_footer(text="NUNU 🔪 | Enjoy!")
        try:
            await channel.send(embed=embed)
            await channel.send(f"{member.mention} Welcome bro! 😎🔥")
        except:
            pass
    # DM Welcome
    try:
        await member.send(f"Hey {member.name}! Welcome to **{member.guild.name}**! 🔥\nMain NUNU hu! Type `!daily` for free coins! Type `!help_nunu` for all commands! 💰")
    except:
        pass

@bot.event
async def on_member_remove(member):
    channel = member.guild.system_channel
    if channel:
        try:
            await channel.send(f"😢 **{member.display_name}** left the server! Bye bye bro!")
        except:
            pass

@bot.event
async def on_ready():
    print(f"NUNU IS ONLINE! {bot.user}")
    await bot.change_presence(activity=discord.Game(name="!help_nunu | !daily | !work"))

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    if message.guild is None:
        await bot.process_commands(message)
        return
    msg = message.content.lower()
    words = msg.split()
    if "nunu" in msg and not msg.startswith("!"):
        if "how are you" in msg or "how r u" in msg or "kaise ho" in msg:
            await message.channel.send(f"{message.author.mention} Bro, I am fully awesome! And you? How are you? 🔥😎")
            return
        if "hello" in words or "hi" in words or "hey" in words:
            await message.channel.send(f"{message.author.mention} Hello bro! How are you? I missed you! 😎❤️")
            return
        if "bored" in msg:
            await message.channel.send(f"{message.author.mention} Bored? Try !gamble 100 or !slots 100! 🎰🔥")
            return
        if "sad" in msg or "depressed" in msg:
            await message.channel.send(f"{message.author.mention} Hey bro, don't be sad! NUNU is here! Try !joke! 😂❤️")
            return
        if "hungry" in msg:
            await message.channel.send(f"{message.author.mention} Bro, go eat something! And do !work for coins! 🍔💰")
            return
        if "rich" in msg or "coins" in msg or "money" in msg:
            coins = coins_data.get(message.author.id, 0)
            await message.channel.send(f"{message.author.mention} Bro, you have {coins} Coins! Do !daily! 💰")
            return
        if "love" in msg:
            await message.channel.send(f"{message.author.mention} Bro, leave love, take !daily! 💰😂")
            return
        if "bye" in msg or "good night" in msg or "goodnight" in msg:
            await message.channel.send(f"{message.author.mention} Good Night bro! See you tomorrow! 🌙🔪")
            return
        if "who are you" in msg or "your name" in msg:
            await message.channel.send(f"{message.author.mention} I am NUNU🔪! The coolest bot! 😎")
            return
        await message.channel.send(random.choice(AI_REPLIES))
        return
    # ===== LEVEL UP SCENE =====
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
            bonus = 100 * new_level
            total = add_coins(uid, bonus)
            embed = discord.Embed(title="🎉 LEVEL UP!", description=f"{message.author.mention} has reached **Level {new_level}**! 🔥", color=discord.Color.gold())
            embed.add_field(name="XP", value=f"{new_xp} XP", inline=True)
            embed.add_field(name="Bonus", value=f"+{bonus} Coins 💰", inline=True)
            embed.add_field(name="Total Coins", value=f"{total} 💰", inline=True)
            embed.set_thumbnail(url=message.author.display_avatar.url)
            try:
                await message.channel.send(embed=embed)
            except:
                await message.channel.send(f"🎉 LEVEL UP! {message.author.mention} Level {new_level}!")
            # Auto Role on Level
            try:
                if new_level == 5:
                    role = discord.utils.get(message.guild.roles, name="VIP")
                    if role: await message.author.add_roles(role)
                if new_level == 10:
                    role = discord.utils.get(message.guild.roles, name="LEGEND")
                    if role: await message.author.add_roles(role)
            except:
                pass
    await bot.process_commands(message)

# ===== CLEAR COMMANDS =====
@bot.command(name="clear")
@commands.has_permissions(manage_messages=True)
async def clear_cmd(ctx, amount: str = "0"):
    # !clear all -> pure channel saaf
    if amount.lower() == "all":
        # Confirm ke liye ek message bhej ke delete karo
        await ctx.send("💀 **CLEARING ALL... Pura channel saaf ho raha hai!**")
        deleted = 0
        while True:
            msgs = await ctx.channel.purge(limit=100)
            deleted += len(msgs)
            if len(msgs) < 100:
                break
            if deleted > 1000:
                break
        await ctx.send(f"✅ **Done! {deleted} messages delete ho gaye! Channel saaf!**", delete_after=5)
        return
    try:
        num = int(amount)
    except:
        await ctx.send("Usage: `!clear 6` ya `!clear all`")
        return
    if num <= 0:
        await ctx.send("Usage: `!clear 6` - Kitne delete karne hai wo likh!")
        return
    if num > 100:
        num = 100
    deleted = await ctx.channel.purge(limit=num+1)
    await ctx.send(f"✅ **{len(deleted)-1} messages delete ho gaye!** 🧹", delete_after=3)

@clear_cmd.error
async def clear_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send(f"{ctx.author.mention} Bhai, tere paas Permission nahi hai! Sirf Admin / Mod hi clear kar sakta hai! 🛡️")

# ===== WARN WITH REASON =====
@bot.command()
@commands.has_permissions(manage_messages=True)
async def warn(ctx, member: discord.Member = None, *, reason="No reason diya"):
    if member is None:
        await ctx.send("Kisko warn karu? `!warn @user Spamming kar raha tha`")
        return
    if member.id == ctx.author.id:
        await ctx.send("Khud ko warn nahi kar sakte bro! 😂")
        return
    warn_data[member.id] = warn_data.get(member.id, 0) + 1
    if member.id not in warn_reasons:
        warn_reasons[member.id] = []
    warn_reasons[member.id].append(f"{warn_data[member.id]}. {reason} - by {ctx.author.display_name}")
    embed = discord.Embed(title="⚠️ WARN!", description=f"{member.mention} ko Warn mila!", color=discord.Color.orange())
    embed.add_field(name="Reason", value=reason, inline=False)
    embed.add_field(name="Warned By", value=ctx.author.mention, inline=True)
    embed.add_field(name="Total Warns", value=f"{warn_data[member.id]}", inline=True)
    embed.set_thumbnail(url=member.display_avatar.url)
    await ctx.send(embed=embed)
    try:
        await member.send(f"⚠️ Tumhe **{ctx.guild.name}** me Warn mila!\n**Reason:** {reason}\n**Total Warns:** {warn_data[member.id]}\nSudhar jao bro!")
    except:
        pass
    if warn_data[member.id] >= 3:
        await ctx.send(f"🚨 {member.mention} ke 3 Warn ho gaye! Admin, dhyan do! Kick karna hai kya?")

@bot.command()
async def warns(ctx, member: discord.Member = None):
    target = member or ctx.author
    total = warn_data.get(target.id, 0)
    if total == 0:
        await ctx.send(f"{target.mention} ke koi Warn nahi hai! Good Boy! ✅")
        return
    reasons = warn_reasons.get(target.id, [])
    text = f"⚠️ **{target.display_name} ke Warns: {total}**\n\n" + "\n".join(reasons)
    await ctx.send(text)

@bot.command()
@commands.has_permissions(manage_messages=True)
async def unwarn(ctx, member: discord.Member = None):
    if member is None:
        await ctx.send("Kiska warn hatana hai? `!unwarn @user`")
        return
    if warn_data.get(member.id, 0) <= 0:
        await ctx.send(f"{member.mention} ke koi Warn nahi hai!")
        return
    warn_data[member.id] -= 1
    if member.id in warn_reasons and warn_reasons[member.id]:
        warn_reasons[member.id].pop()
    await ctx.send(f"✅ {member.mention} ka ek Warn maaf ho gaya! Bache hue: {warn_data[member.id]}")

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}! NUNU🔪 is here!")
@bot.command()
async def joke(ctx):
    await ctx.send(random.choice(JOKES))
@bot.command()
async def meme(ctx):
    await ctx.send(random.choice(MEMES))
@bot.command()
async def roast(ctx, member: discord.Member = None):
    if member is None:
        await ctx.send(f"{ctx.author.mention} " + random.choice(ROASTS))
        return
    await ctx.send(f"{member.mention} " + random.choice(ROASTS))
@bot.command()
async def rank(ctx, member: discord.Member = None):
    target = member or ctx.author
    xp = xp_data.get(target.id, 0)
    level, next_need = get_level(xp)
    embed = discord.Embed(title=f"🏆 {target.display_name}'s Rank", color=discord.Color.gold())
    embed.add_field(name="Level", value=f"{level}", inline=True)
    embed.add_field(name="XP", value=f"{xp} / {next_need}", inline=True)
    embed.add_field(name="Next Level", value=f"{next_need - xp} XP remaining", inline=False)
    embed.add_field(name="Coins", value=f"{coins_data.get(target.id, 0)} 💰", inline=True)
    embed.set_thumbnail(url=target.display_avatar.url)
    await ctx.send(embed=embed)
@bot.command()
async def leaderboard(ctx):
    if not xp_data:
        await ctx.send("No one has XP yet!")
        return
    sorted_users = sorted(xp_data.items(), key=lambda x: x[1], reverse=True)[:10]
    text = "**🏆 LEADERBOARD - TOP 10**\n\n"
    for i, (uid, xp) in enumerate(sorted_users, 1):
        member = ctx.guild.get_member(uid)
        name = member.display_name if member else f"User {uid}"
        level, _ = get_level(xp)
        text += f"{i}. **{name}** - Level {level} | {xp} XP | {coins_data.get(uid, 0)} Coins\n"
    await ctx.send(text)
@bot.command()
async def daily(ctx):
    uid = ctx.author.id
    now = time.time()
    if uid in last_daily and now - last_daily[uid] < 86400:
        left = int((86400 - (now - last_daily[uid])) // 3600)
        await ctx.send(f"{ctx.author.mention} Daily already liya! {left} hours baad aana! ⏳")
        return
    last_daily[uid] = now
    total = add_coins(uid, 500)
    await ctx.send(f"🎁 **DAILY!** {ctx.author.mention} got **500 Coins**! Total: {total} 💰")
@bot.command()
async def work(ctx):
    uid = ctx.author.id
    now = time.time()
    if uid in last_work and now - last_work[uid] < 60:
        left = int(60 - (now - last_work[uid]))
        await ctx.send(f"{ctx.author.mention} Wait {left} sec! ⏳")
        return
    last_work[uid] = now
    jobs = [("Chef", 120), ("Driver", 150), ("Bug Fix", 200), ("Meme Seller", 90), ("Guard", 180)]
    job, amount = random.choice(jobs)
    total = add_coins(uid, amount)
    await ctx.send(f"💼 **WORK!** {job} - **{amount} Coins**! Total: {total} 💰")
@bot.command()
async def balance(ctx, member: discord.Member = None):
    target = member or ctx.author
    await ctx.send(f"💰 {target.mention} has **{coins_data.get(target.id, 0)} Coins**!")
@bot.command()
async def bal(ctx, member: discord.Member = None):
    target = member or ctx.author
    await ctx.send(f"💰 {target.mention} has **{coins_data.get(target.id, 0)} Coins**!")
@bot.command()
async def transfer(ctx, member: discord.Member = None, amount: int = 0):
    if member is None or amount <= 0:
        await ctx.send("Usage: `!transfer @user 100`")
        return
    if coins_data.get(ctx.author.id, 0) < amount:
        await ctx.send(f"Bro, you only have {coins_data.get(ctx.author.id, 0)} Coins!")
        return
    coins_data[ctx.author.id] -= amount
    add_coins(member.id, amount)
    await ctx.send(f"💸 {ctx.author.mention} sent **{amount}** to {member.mention}!")
@bot.command()
async def rob(ctx, member: discord.Member = None):
    if member is None:
        await ctx.send("`!rob @user`")
        return
    victim = coins_data.get(member.id, 0)
    if victim < 100:
        await ctx.send(f"{member.mention} is too poor! 😂")
        return
    if random.random() < 0.5:
        stolen = random.randint(50, min(200, victim))
        coins_data[member.id] -= stolen
        add_coins(ctx.author.id, stolen)
        await ctx.send(f"😈 **ROB SUCCESS!** Stole **{stolen}** from {member.mention}!")
    else:
        coins_data[ctx.author.id] = max(0, coins_data.get(ctx.author.id, 0)-100)
        await ctx.send(f"🚨 **CAUGHT!** Paid 100 fine! 😂")
@bot.command()
async def gamble(ctx, amount: int = 0):
    uid = ctx.author.id
    coins = coins_data.get(uid, 0)
    if amount <= 0 or amount > coins:
        await ctx.send(f"Bro, you have {coins} Coins! `!gamble 100`")
        return
    if random.choice([True, False]):
        coins_data[uid] = coins + amount
        await ctx.send(f"🎉 **WON!** +{amount} Total: {coins_data[uid]} 💰")
    else:
        coins_data[uid] = coins - amount
        await ctx.send(f"😢 **LOST!** -{amount} Remaining: {coins_data[uid]} 💔")
@bot.command()
async def slots(ctx, amount: int = 0):
    uid = ctx.author.id
    coins = coins_data.get(uid, 0)
    if amount <= 0 or amount > coins:
        await ctx.send(f"Bro, you have {coins} Coins!")
        return
    emojis = ["🍒","🍋","💎","🔪","⭐","💰"]
    a,b,c = random.choice(emojis), random.choice(emojis), random.choice(emojis)
    result = f"{a} | {b} | {c}"
    if a==b==c:
        win = amount*5
        coins_data[uid] = coins+win
        await ctx.send(f"🎰 {result}\n**JACKPOT!** +{win} Total: {coins_data[uid]} 💰")
    elif a==b or b==c or a==c:
        coins_data[uid] = coins+amount
        await ctx.send(f"🎰 {result}\n**NICE!** +{amount} Total: {coins_data[uid]}")
    else:
        coins_data[uid] = coins-amount
        await ctx.send(f"🎰 {result}\n**LOST!** -{amount} Remaining: {coins_data[uid]}")
@bot.command()
async def coinflip(ctx, amount: int = 0, choice: str = ""):
    choice = choice.lower()
    if amount <= 0 or choice not in ["heads","tails","head","tail"]:
        await ctx.send("Usage: `!coinflip 100 heads`")
        return
    uid = ctx.author.id
    coins = coins_data.get(uid, 0)
    if amount > coins:
        await ctx.send(f"Bro, you have {coins}!")
        return
    result = random.choice(["heads","tails"])
    if result == choice or result.startswith(choice):
        coins_data[uid] = coins+amount
        await ctx.send(f"🪙 **{result}**! **WON!** +{amount} Total: {coins_data[uid]} 💰")
    else:
        coins_data[uid] = coins-amount
        await ctx.send(f"🪙 **{result}**! **LOST!** -{amount} Remaining: {coins_data[uid]} 💔")
@bot.command()
async def shop(ctx):
    embed = discord.Embed(title="🛒 NUNU SHOP", color=discord.Color.green())
    embed.add_field(name="👑 VIP - 5000", value="`!buy vip`", inline=False)
    embed.add_field(name="🔥 LEGEND - 10000", value="`!buy legend`", inline=False)
    embed.add_field(name="💎 KING - 20000", value="`!buy king`", inline=False)
    await ctx.send(embed=embed)
@bot.command()
async def buy(ctx, item: str = ""):
    item = item.lower()
    prices = {"vip":5000,"legend":10000,"king":20000}
    if item not in prices:
        await ctx.send("`!buy vip` / `!buy legend` / `!buy king`")
        return
    uid = ctx.author.id
    coins = coins_data.get(uid, 0)
    price = prices[item]
    if coins < price:
        await ctx.send(f"Need {price}, you have {coins}!")
        return
    coins_data[uid] = coins-price
    role = discord.utils.get(ctx.guild.roles, name=item.upper())
    if role:
        try: await ctx.author.add_roles(role)
        except: pass
    await ctx.send(f"🎉 Bought {item.upper()}! Remaining: {coins_data[uid]} 💰")
@bot.command()
async def help_nunu(ctx):
    embed = discord.Embed(title="🔪 NUNU BOT - HELP", color=discord.Color.red())
    embed.add_field(name="🎉 Fun", value="!hello\n!joke\n!meme\n!roast @user", inline=True)
    embed.add_field(name="💰 Economy", value="!daily\n!work\n!balance\n!transfer\n!rob\n!gamble\n!slots\n!coinflip", inline=True)
    embed.add_field(name="🏆 Level", value="!rank\n!leaderboard", inline=True)
    embed.add_field(name="🛡️ Mod", value="!warn @user reason\n!warns @user\n!unwarn @user\n!clear 6\n!clear all", inline=True)
    embed.add_field(name="🤖 AI Chat", value="Type `nunu how are you`", inline=False)
    await ctx.send(embed=embed)

bot.run(os.environ.get("TOKEN"))
