import discord
from discord.ext import commands
from settings import *
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='¡', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def bye(ctx):
    await ctx.send(f'Adios ):')

@bot.command()
async def cmds(ctx):
    await ctx.send(f''
                   'comandos: ¡hello ¡heh ¡bye ¡saludo_nombre (tu nombre) ¡suma (numero1  numero2(tambien puede ser restar multiplicar y dividir (el nombre es comando)))''')

@bot.command()
async def saludo_nombre(ctx, nombre:str):
    await ctx.send(f'bienvenido {nombre} a mi servidor! ')

@bot.command()
async def suma(ctx, numero1:int, numero2:int):
    await ctx.send(f'la suma de {numero1} + {numero2} = {numero1 + numero2}')

@bot.command()
async def resta(ctx, numero1:int, numero2:int):
    await ctx.send(f'la resta de {numero1} - {numero2} = {numero1 - numero2}')

@bot.command()
async def multiplicar(ctx, numero1:int, numero2:int):
    await ctx.send(f'la multiplicacion de {numero1} x {numero2} = {numero1 * numero2}')

@bot.command()
async def dividir (ctx, numero1:int, numero2:int):
    await ctx.send(f'la division de {numero1} / {numero2} = {numero1 / numero2}')

@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

bot.run(token)
