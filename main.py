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

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# ================= ROASTS =================
roasts = [
    "Bhai leave it, you can't do it!",
    "Bhai your brain is on airplane mode!",
    "Bhai you are so slow, even a turtle will win!",
    "Bhai tu itna pro hai ki tutorial dekh ke bhi fail ho jata hai!",
    "Bhai tera gameplay dekh ke mera phone hang ho gaya!",
    "Bhai tu roast nahi, toast hai, sab sek dete hain!",
    "Bhai tu exam me bhi Google pe bharosa karta hai!",
    "Bhai teri English dekh ke dictionary ne suicide kar liya!",
    "Bhai tu itna lazy hai, aalsi bhi tujhse inspire hota hai!",
    "Bhai tu bolta kam hai, bakwas zyada hai!",
    "Bhai teri smile dekh ke WiFi disconnect ho gaya!",
    "Bhai tu agar 1 rupee hota na, to bhi khota hota!",
    "Bhai tera dimaag 2G speed pe chalta hai!",
    "Bhai tu game me bhi AFK rehta hai, real life me bhi AFK hai!",
    "Bhai tu legend nahi, lag-end hai!",
    "Bhai tera aim dekh ke enemy ne khud ko surrender kar diya!",
    "Bhai tu maths me itna weak hai, calculator bhi tujhe dekh ke ro de!",
    "Bhai tu itna noob hai, bot bhi tujhe kill karke flex karta hai!",
    "Bhai teri strategy dekh ke Nunu bhi retire ho gaya!",
    "Bhai tu lobby me aate hi sab bolte hain - aa gaya free kill!",
    "Bhai tera rank dekh ke bronze bhi sharma jaye!",
    "Bhai tu homework bhi ChatGPT se karwata hai, fir bhi galat!",
    "Bhai tu pro banne chala tha, noob ka certificate leke aa gaya!",
]

# ================= 11th ECONOMICS =================
eco_data = {
    "elasticity": "**Price Elasticity of Demand (Ed)**\nFormula: Ed = % Change in Qd / % Change in Price\nExample: P 10 se 12, Q 100 se 80\nEd = (-20/100) / (2/10) = -1\n**Answer: Unitary Elastic**",
    "demand": "**Law of Demand:** Price ⬆️ = Demand ⬇️\nQd = a - bP\nExample: Qd = 100 - 2P, P=10\nQd = 80",
    "supply": "**Law of Supply:** Price ⬆️ = Supply ⬆️\nQs = a + bP\nExample: Qs = 20 + 3P, P=10\nQs = 50",
    "equilibrium": "**Market Equilibrium:**\nQd = Qs\nExample: Qd = 100 - 2P, Qs = 20 + 2P\nP = 20, Q = 60",
    "national income": "**National Income:**\nGDP = C + I + G + (X - M)\nNNP = Rent + Wages + Interest + Profit",
    "gdp": "**GDP = C + I + G + (X - M)**\nExample: C=500, I=200, G=300, X=150, M=100\nGDP = 1050",
    "gnp": "**GNP = GDP + NFIA**\nExample: GDP=1000, NFIA=50\nGNP = 1050",
    "mean": "**Mean = Sum / N**\nExample: 10, 20, 30\nMean = 20",
    "median": "**Median = Beech wali value**\nExample: 5, 10, 15, 20, 25\nMedian = 15",
    "mode": "**Mode = Sabse zyada baar aane wali**\nExample: 2, 3, 3, 5, 3\nMode = 3",
    "range": "**Range = Max - Min**\nExample: 90 - 10 = 80",
    "consumer": "**Consumer Equilibrium:**\nMUx / Px = MUy / Py",
    "cost": "**Cost:**\nTC = TFC + TVC\nAC = TC / Q\nMC = ΔTC / ΔQ",
    "revenue": "**Revenue:**\nTR = P x Q\nAR = TR / Q = P\nMR = ΔTR / ΔQ",
    "utility": "**MU = TU(n) - TU(n-1)**\nExample: TU 1st=10, 2nd=18\nMU = 8",
    "production": "**Production:**\nTP = Total, AP = TP / Units, MP = ΔTP / ΔUnits",
    "money": "**Money Multiplier = 1 / CRR**\nExample: CRR 10% -> Multiplier = 10",
    "inflation": "**Inflation:** Price level badhna\nReal Income = (Nominal / Price Index) x 100",
    "unemployment": "**Unemployment Rate = (Unemployed / Labour Force) x 100**\nExample: 20/200 x 100 = 10%",
    "poverty": "**Poverty Line:** Rural 2400 cal, Urban 2100 cal",
}

def calc_eco(text):
    nums = [float(x) for x in re.findall(r"\d+\.?\d*", text)]
    if "elasticity" in text and len(nums) >= 4:
        p1, p2, q1, q2 = nums[0], nums[1], nums[2], nums[3]
        dp = p2 - p1
        dq = q2 - q1
        if p1 != 0 and q1 != 0 and dp != 0:
            ed = (dq/q1) / (dp/p1)
            return f"**NUNU ne Calculate kar diya! 📚**\nP1={p1}, P2={p2}, Q1={q1}, Q2={q2}\nEd = **{ed:.2f}**"
    if "mean" in text and len(nums) >= 2:
        m = sum(nums)/len(nums)
        return f"**Mean = Sum / N**\nSum = {sum(nums)}, N = {len(nums)}\n**Mean = {m:.2f}**"
    if "gdp" in text and len(nums) >= 5:
        c,i,g,x,mm = nums[0],nums[1],nums[2],nums[3],nums[4]
        gdp = c+i+g+(x-mm)
        return f"**GDP = C+I+G+(X-M)**\n= {c}+{i}+{g}+({x}-{mm}) = **{gdp}**"
    return None

@bot.event
async def on_ready():
    print(f"{bot.user} IS ONLINE!")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash commands")
    except Exception as e:
        print(e)

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    msg = message.content.lower().strip()
    clean = re.sub(r"[^a-z0-9 ]", "", msg)
    if clean in ["iam pro", "i am pro", "im pro", "i m pro", "mai pro hu", "main pro hu", "me pro hu", "iam proo"]:
        await message.channel.send("who said?🙅‍♀️")
        return
    if clean in ["iam hungry", "i am hungry", "im hungry", "i m hungry", "mujhe bhook lagi", "bhook lagi", "bhook lag rahi"]:
        await message.channel.send("same same")
        return
    if "tri9ple" in clean and "always" in clean:
        await message.channel.send("Always cooked🤣")
        return
    if clean == "supernova" or clean == "supernova op":
        await message.channel.send("my goat⚔️")
        return
    if clean in ["good morning", "gm", "good morning nunu", "good morning bhai"]:
        await message.channel.send("Iam lazy ehhh")
        return
    if clean in ["good night", "gn", "good night nunu", "good night bhai"]:
        await message.channel.send("I wanna play more xD")
        return
    if msg.startswith("!eco") or "economics" in msg or "eco numerical" in msg or "11th economics" in msg:
        calc = calc_eco(msg)
        if calc:
            await message.channel.send(calc)
            return
        for key, ans in eco_data.items():
            if key in msg:
                await message.channel.send(ans)
                return
             await message.channel.send("NUNU Economics - !eco elasticity likh!")

