"""
Discord Bot - moderation, utilities and a warm welcome.

Setup: see README.md. Requires DISCORD_TOKEN in a .env file.
"""

import os
import random

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
PREFIX = os.getenv("PREFIX", "!")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents, help_command=None)


@bot.event
async def on_ready():
    await bot.change_presence(activity=discord.Game(name=f"{PREFIX}help"))
    print(f"Logged in as {bot.user} ({bot.user.id})")


@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="welcome")
    if channel:
        await channel.send(
            f"Welcome {member.mention} to **{member.guild.name}**! Grab a role and say hi."
        )


@bot.event
async def on_message(message):
    if message.author.bot:
        return
    if "hello" in message.content.lower() and random.random() < 0.2:
        await message.channel.send(f"Hello {message.author.mention}!")
    await bot.process_commands(message)


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("You don't have permission to use that.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"Missing argument: `{error.param.name}`")
    elif isinstance(error, commands.CommandNotFound):
        return
    else:
        await ctx.send(f"Error: `{error}`")


@bot.command(help="Check the bot latency")
async def ping(ctx):
    await ctx.send(f"Pong! `{round(bot.latency * 1000)} ms`")


@bot.command(help="Show a member's avatar")
async def avatar(ctx, member: discord.Member = None):
    member = member or ctx.author
    await ctx.send(member.display_avatar.url)


@bot.command(help="Quick info about a member")
async def userinfo(ctx, member: discord.Member = None):
    member = member or ctx.author
    embed = discord.Embed(title=str(member), color=discord.Color.gold())
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="ID", value=member.id)
    embed.add_field(name="Joined", value=discord.utils.format_dt(member.joined_at, "D"))
    embed.add_field(name="Created", value=discord.utils.format_dt(member.created_at, "D"))
    await ctx.send(embed=embed)


@bot.command(help="Delete the last N messages (manage_messages)")
@commands.has_permissions(manage_messages=True)
async def purge(ctx, amount: int = 10):
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"Deleted {amount} messages.", delete_after=3)


@bot.command(help="Kick a member (kick_members)")
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="No reason given"):
    await member.kick(reason=reason)
    await ctx.send(f"Kicked **{member}** - {reason}")


@bot.command(help="Give a role to a member (manage_roles)")
@commands.has_permissions(manage_roles=True)
async def giverole(ctx, member: discord.Member, role: discord.Role):
    await member.add_roles(role)
    await ctx.send(f"Gave **{role.name}** to {member.mention}")


@bot.command(help="Roll dice, e.g. !roll 2d6")
async def roll(ctx, dice: str = "1d6"):
    try:
        count, sides = map(int, dice.lower().split("d"))
        results = [random.randint(1, sides) for _ in range(count)]
    except ValueError:
        return await ctx.send("Format: `!roll 2d6`")
    await ctx.send(f"🎲 {' + '.join(map(str, results))} = **{sum(results)}**")


@bot.command(help="Flip a coin")
async def coinflip(ctx):
    await ctx.send(random.choice(["Heads!", "Tails!"]))


@bot.command(name="help", help="List every command")
async def help_(ctx):
    embed = discord.Embed(title="Commands", color=discord.Color.gold())
    for cmd in sorted(bot.commands, key=lambda c: c.name):
        embed.add_field(name=f"{PREFIX}{cmd.name}", value=cmd.help or "-", inline=False)
    await ctx.send(embed=embed)


if not TOKEN:
    raise SystemExit("DISCORD_TOKEN missing - copy .env.example to .env and fill it in.")

bot.run(TOKEN)
