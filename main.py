import discord
from discord.ext import commands
import json
import os

CARGO_ID = 1446878840516509868
ID_FILE = "id.json"

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Carregar IDs
def load_ids():
    try:
        with open(ID_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

# Salvar IDs
def save_ids(data):
    with open(ID_FILE, "w") as f:
        json.dump(data, f, indent=4)

@bot.event
async def on_ready():
    print(f"Bot online como {bot.user}")

# Comando para gerar ID
@bot.command()
async def id(ctx, membro: discord.Member, novo_id: str):
    if not novo_id.isdigit() or len(novo_id) > 3:
        return await ctx.reply("❌ ID inválido. Use apenas números, máximo 3 dígitos.")

    data = load_ids()

    data[str(membro.id)] = novo_id
    save_ids(data)

    try:
        await membro.edit(nick=f"{novo_id} | {membro.name}")
    except:
        pass

    embed = discord.Embed(
        title="🟦 ID Registrado",
        description=f"O membro {membro.mention} recebeu o ID **{novo_id}**.",
        color=discord.Color.blue()
    )

    await ctx.reply(embed=embed)

# Remover ID
@bot.command()
async def removeid(ctx, membro: discord.Member):
    data = load_ids()

    if str(membro.id) not in data:
        return await ctx.reply("❌ Este usuário não possui ID salvo.")

    antigo = data[str(membro.id)]
    del data[str(membro.id)]
    save_ids(data)

    try:
        await membro.edit(nick=membro.name)
    except:
        pass

    embed = discord.Embed(
        title="🟥 ID Removido",
        description=f"O ID **{antigo}** do membro {membro.mention} foi removido.",
        color=discord.Color.red()
    )

    await ctx.reply(embed=embed)

bot.run(os.getenv("TOKEN"))