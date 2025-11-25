
import discord
from discord.ext import commands
import random

description = '''Um exemplo de bot para demonstrar a extensão discord.ext.commands.
módulo.

Aqui estão sendo apresentados diversos comandos utilitários.'''

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='?', description=description, intents=intents)


@bot.event
async def on_ready():
    print(f'legado como {bot.user} (ID: {bot.user.id})')
    print('------')


@bot.command()
async def add(ctx, left: int, right: int):
    """Somando dois números."""
    await ctx.send(left + right)


@bot.command()
async def roll(ctx, dice: str):
    """Lança um dado no formato NdN."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('O formato deve ser em NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)


@bot.command(description='Para quando você quiser resolver as coisas de outra maneira.')
async def choose(ctx, *choices: str):
    """Escolha entre várias opções.."""
    await ctx.send(random.choice(choices))


@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repete uma mensagem várias vezes."""
    for i in range(times):
        await ctx.send(content)


@bot.command()
async def joined(ctx, member: discord.Member):
    """Indica quando um membro se juntou."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')


@bot.group()
async def cool(ctx):
    """Indica se um usuário é legal..

    Na realidade, isso apenas verifica se um subcomando está sendo invocado..
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} não é legal')


@cool.command(name='bot')
async def _bot(ctx):
    """Is the bot cool?"""
    await ctx.send('Sim, o robô é legal..')


bot.run('token')
