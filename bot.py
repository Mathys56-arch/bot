import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from collections import defaultdict

load_dotenv()

TOKEN = os.getenv("TOKEN")

casier = defaultdict(list)

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="+", intents=intents)

@bot.command()
async def casier(ctx, member: discord.Member):
    cases = casier[member.id]

    if not cases:
        await ctx.send(f"📁 Casier vide pour {member.mention}")
        return

    message = f"📁 CASIER DE {member.name}\n\n"

    for i, case in enumerate(cases, 1):
        message += (
            f"{i}. {case['action']}\n"
            f"   👮 Modérateur : {case['moderator']}\n"
            f"   📄 Raison : {case['reason']}\n\n"
        )

    await ctx.send(message)

def add_case(user, moderator, action, reason):
    casier[user.id].append({
        "action": action,
        "moderator": moderator.name,
        "reason": reason if reason else "Aucune raison"
    })

from collections import defaultdict

warnings = defaultdict(int)

@bot.command()
@commands.has_permissions(moderate_members=True)
async def warn(ctx, member: discord.Member, *, reason=None):
    warnings[member.id] += 1

    # Message dans le salon
    await ctx.send("LE MEMBRE A BIEN ETE AVERTI ! GARE A TOI LA PROCHAINE FOIS")

    # Message privé (DM)
    try:
        await member.send(
            "BONJOUR TOI ! JUSTE POUR TE RAPPELER QUE TU AS ETE AVERTI ALORS TIENS TOI TRANQUILLE D'ACCORD ??\n"
            "https://tenor.com/brmcOToEhbE.gif"
        )
    except:
        await ctx.send("⚠️ Impossible d'envoyer le MP au membre.")
        add_case(member, ctx.author, "WARN", reason)

@bot.event
async def on_member_update(before, after):
    if before.premium_since is None and after.premium_since is not None:

        channel = after.guild.get_channel(1419256380375961691)

        if channel:
            await channel.send(
                f"## Un énorme merci à {after.mention} pour son boost de goat et vive CAINE ! ||@everyone||\n"
                "https://i.redd.it/oc2qe6ktqmrg1.gif"
            )

@bot.event
async def on_member_join(member):
    channel = member.guild.get_channel(1419256585049608213)

    if channel:
        await channel.send(
            f"BIENVENUE DANS LE CIRQUE {member.mention} !!\nhttps://tenor.com/gQyxhdq27sO.gif"
        )

@bot.event
async def on_reaction_add(reaction, user):
    if user.bot:
        return

    if str(reaction.emoji) == "🦧":
        channel = reaction.message.channel

        await channel.send(
            f"{user.mention} TU AS UN SOUCIS A REACT ??\nhttps://tenor.com/bH0A4ZJNixS.gif"
        )

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    content = message.content.lower()

    # elite / prince
    if "elite" in content or "prince" in content:
        await message.channel.send(
            "C'EST MON CREATEEEUUUR !!\nhttps://tenor.com/vz3eRE9sk0c.gif"
        )

    # caine / tadc
    if "caine" in content or "tadc" in content or "the amazing digital circus" in content:
        await message.channel.send(
            "ON DIRAIT QUE ÇA PARLE DE MOI...\nhttps://tenor.com/H6tmASPkgW.gif"
        )

    # salutations
    if any(word in content for word in ["slt", "bonjour", "bjr", "coucou", "cc"]):
        await message.channel.send(f"BIEN LE BONJOUR {message.author.mention}!!")

    await bot.process_commands(message)

@bot.command()
@commands.has_permissions(moderate_members=True)
async def unmute(ctx, member: discord.Member, *, reason=None):
    await member.timeout(None, reason=reason)
    await ctx.send("🔊 LE MEMBRE A RETROUVE SA VOIX !")

@bot.event
async def on_ready():
    print(f"{bot.user} est connecté !")

@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong !")
    

from discord.errors import Forbidden

@bot.command()
@commands.has_permissions(moderate_members=True)
async def mute(ctx, member: discord.Member, time: str, *, reason=None):

    import datetime
    import re

    def parse_time(time_str):
        seconds = 0
        matches = re.findall(r"(\d+)([smh])", time_str)

        for value, unit in matches:
            value = int(value)
            if unit == "s":
                seconds += value
            elif unit == "m":
                seconds += value * 60
            elif unit == "h":
                seconds += value * 3600
        return seconds

    seconds = parse_time(time)

    duration = discord.utils.utcnow() + datetime.timedelta(seconds=seconds)

    try:
        await member.timeout(duration, reason=reason)
        await ctx.send(f"🔇 LE MEMBRE N'A PLUS DROIT A LA PAROLE PENDANT {time} !")

    except Forbidden:
        await ctx.send("⚠️ OH ! JE CRAINS QUE JE NE PEUX FAIRE TAIRE MON SUPERIEUR")
        add_case(member, ctx.author, "MUTE", reason)


    print("BOT START")

bot.run(TOKEN)
    