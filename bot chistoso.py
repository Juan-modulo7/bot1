import discord
import random
import os
from discord.ext import commands
TOKEN = "MTQ4NjExNDQwNTk3MTM5ODc4OA.GodAGr.Miw4QzSzQUkJjlj7s_59D4SIU3G1ohXGc5wt6o"
intents = discord.Intents.default()
intents.message_content = True  # OBLIGATORIO para prefijos
bot = commands.Bot(command_prefix="", intents=intents)
@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")
@bot.command()
async def chiste1(ctx):
    await ctx.send("¿Qué hace un pez en el gimnasio? ¡Nada, es un nadador!")
@bot.command()
async def chiste2(ctx):
    await ctx.send("¿Por qué los pájaros no usan Facebook? Porque ya tienen Twitter.")
@bot.command()
async def chiste3(ctx):
    await ctx.send("¿Qué le dijo un jardinero a otro? !Disfruta la vida mientras podamos!")
@bot.command()
async def chiste4(ctx):
    await ctx.send("¿Qué le dijo un pez a otro? ¡Nada, nada!")
@bot.command()
async def chiste5(ctx):
    await ctx.send("¿Por qué los gatos no usan computadoras? Porque prefieren los ratones.")
@bot.command()
async def chiste6(ctx):
    await ctx.send("¿Qué le dijo un perro a otro? ¡Guau, qué chiste tan malo!")
@bot.command()
async def chiste7(ctx):
    await ctx.send("me quede sin chistes, lo siento :(")

bot.run(TOKEN)