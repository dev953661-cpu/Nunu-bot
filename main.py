import discord
from discord.ext import commands
import os, random
from flask import Flask
from threading import Thread

app = Flask('')
@app.route('/')
def home():
    return "NUNU IS ALIVE!"
def run():
    app.run(host='0.0.0.0', port=8080)
Thread(target=run).start()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} IS ONLINE!")
    try:
        synced = await bot.tree.sync()
        print(f"{len(synced)} commands synced!")
    except Exception as e:
        print(e)

@bot.tree.command(name="hi", description="Say hi to NUNU")
async def hi(interaction: discord.Interaction):
    await interaction.response.send_message(f"Hey {interaction.user.mention}! What's up bro? 😎")

@bot.tree.command(name="ping", description="Check if NUNU is alive")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"PONG! {round(bot.latency*1000)}ms 🔥 NUNU IS ALIVE!")

@bot.tree.command(name="hello", description="Say hello")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message("Yo! Hello bro! How are you doing? 🔥")

@bot.tree.command(name="roast", description="Roast someone")
async def roast(interaction: discord.Interaction, user: discord.Member = None):
    target = user.mention if user else interaction.user.mention
    roasts = ["Bro, your WiFi is faster than your brain!", "Bro, even Google can't find you!", "Bro, your brain is on airplane mode!", "Bro, you are so slow, even a turtle wins against you!"]
    await interaction.response.send_message(f"{target} {random.choice(roasts)} 🔥")

@bot.tree.command(name="joke", description="Hear a funny joke")
async def joke(interaction: discord.Interaction):
    jokes = ["Why did the student eat his homework? Because the teacher said it was a piece of cake! 😂", "Why don't skeletons fight each other? They don't have the guts!", "I told my computer I needed a break, and now it won't stop sending me KitKat ads!"]
    await interaction.response.send_message(random.choice(jokes))

@bot.tree.command(name="userinfo", description="See user info")
async def userinfo(interaction: discord.Interaction, user: discord.Member = None):
    u = user or interaction.user
    embed = discord.Embed(title=f"{u.name}'s Info", color=discord.Color.blue())
    embed.add_field(name="Name", value=u.mention, inline=True)
    embed.add_field(name="ID", value=u.id, inline=True)
    embed.add_field(name="Joined", value=u.joined_at.strftime("%d-%m-%Y"), inline=True)
    embed.set_thumbnail(url=u.display_avatar.url)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="avatar", description="See someone's avatar in big size")
async def avatar(interaction: discord.Interaction, user: discord.Member = None):
    u = user or interaction.user
    await interaction.response.send_message(u.display_avatar.url)

@bot.tree.command(name="serverinfo", description="See server info")
async def serverinfo(interaction: discord.Interaction):
    g = interaction.guild
    await interaction.response.send_message(f"**{g.name}** has {g.member_count} members! 🔥 Owner: {g.owner.mention}")

@bot.tree.command(name="clear", description="Delete messages")
async def clear(interaction: discord.Interaction, amount: int = 5):
    if not interaction.user.guild_permissions.manage_messages:
        await interaction.response.send_message("Bro, you don't have permission!", ephemeral=True)
        return
    await interaction.response.defer(ephemeral=True)
    await interaction.channel.purge(limit=amount+1)
    await interaction.followup.send(f"Deleted {amount} messages! 🧹", ephemeral=True)

@bot.tree.command(name="kick", description="Kick someone")
async def kick(interaction: discord.Interaction, user: discord.Member, reason: str = "No reason"):
    if not interaction.user.guild_permissions.kick_members:
        await interaction.response.send_message("Bro, you don't have permission!", ephemeral=True)
        return
    await user.kick(reason=reason)
    await interaction.response.send_message(f"{user.mention} got kicked! Bye bye 👋")

@bot.tree.command(name="help", description="Show all NUNU commands")
async def help_command(interaction: discord.Interaction):
    await interaction.response.send_message(
        "**NUNU Commands 😎**\n"
        "/hi - Say Hi\n"
        "/hello - Say Hello\n"
        "/ping - Check Ping\n"
        "/roast - Roast Someone\n"
        "/joke - Tell a Joke\n"
        "/userinfo - Show User Info\n"
        "/goodnight - Say Good Night\n"
        "/goodmorning - Say Good Morning\n"
        "/howareyou - Ask How Are You\n"
        "/nandini - About Nandini"
    )
@bot.tree.command(name="goodnight", description="Say goodnight to NUNU")
async def goodnight(interaction: discord.Interaction):
    await interaction.response.send_message("Eh good night 😴")

@bot.tree.command(name="goodmorning", description="Say good morning to NUNU")
async def goodmorning(interaction: discord.Interaction):
    await interaction.response.send_message("Ehh Good morning 🙏")

@bot.tree.command(name="howareyou", description="Ask NUNU how are you")
async def howareyou(interaction: discord.Interaction):
    await interaction.response.send_message("Why? Iam fine ye😑")

@bot.tree.command(name="nandini", description="Ask about Nandini")
async def nandini(interaction: discord.Interaction):
    await interaction.response.send_message("she's mine 😑😑")
bot.run(os.getenv("TOKEN"))

