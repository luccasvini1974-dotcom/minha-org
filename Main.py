import discord
from discord.ext import commands
import json
from tabela import gerar_tabela

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="/", intents=intents)

def carregar():
    with open("database.json","r") as f:
        return json.load(f)

def salvar(dados):
    with open("database.json","w") as f:
        json.dump(dados,f,indent=4)

@bot.event
async def on_ready():
    print("BOT ONLINE 24H")

@bot.command()
async def fila1v1(ctx):

    dados = carregar()

    if ctx.author.id not in dados["fila_1v1"]:
        dados["fila_1v1"].append(ctx.author.id)
        salvar(dados)

        await ctx.send(f"{ctx.author.mention} entrou na fila!")

    if len(dados["fila_1v1"]) >= 2:

        p1 = dados["fila_1v1"].pop(0)
        p2 = dados["fila_1v1"].pop(0)

        salvar(dados)

        guild = ctx.guild
        categoria = discord.utils.get(guild.categories,name="CAMP")

        canal = await guild.create_text_channel(
            f"1v1-{p1}-{p2}",
            category=categoria
        )

        await canal.send(f"<@{p1}> VS <@{p2}>")

@bot.command()
async def pagar(ctx):

    await ctx.send("Envie o PIX e aguarde ADM confirmar!")

@bot.command()
async def confirmar(ctx):

    await ctx.send("Pagamento confirmado!")

@bot.command()
async def finalizar(ctx,nome,posicao:int,kills:int,booyah:int):

    tabela_pontos=[12,9,8,7,6,5,4,3,2,1]

    dados = carregar()

    for t in dados["times"]:
        if t["nome"]==nome:
            t["pontos"]+=tabela_pontos[posicao-1]
            t["pontos"]+=kills
            t["pontos"]+=booyah*3

    salvar(dados)

    gerar_tabela()

    await ctx.send(file=discord.File("tabela.png"))

bot.run("MTQ3NTg2OTc1NTM0Mzg5NjY2NA.GCtSSx.wTkRfMp3BXqJ3f4Sl795lQpzNLb7dVyWDXPCwA")