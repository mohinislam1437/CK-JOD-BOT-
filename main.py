
import os
import discord
from discord import app_commands
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    try:
        await bot.tree.sync()
        print("CK JOD commands synced!")
    except Exception as e:
        print(f"Sync error: {e}")

    print(f"CK JOD is online: {bot.user}")


@bot.tree.command(name="ping", description="Check bot response")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(
        f"Pong! {round(bot.latency * 1000)} ms",
        ephemeral=True
    )


@bot.tree.command(name="join", description="Join your voice channel")
async def join(interaction: discord.Interaction):
    if interaction.guild is None:
        return await interaction.response.send_message(
            "Use this command inside a server.",
            ephemeral=True
        )

    member = interaction.user

    if not isinstance(member, discord.Member) or not member.voice:
        return await interaction.response.send_message(
            "আগে Voice Channel-এ Join করো!",
            ephemeral=True
        )

    channel = member.voice.channel
    await interaction.response.defer(ephemeral=True)

    try:
        vc = interaction.guild.voice_client

        if vc and vc.is_connected():
            if vc.channel != channel:
                await vc.move_to(channel)
        else:
            await channel.connect()

        await interaction.followup.send(
            f"✅ CK JOD joined {channel.name}!",
            ephemeral=True
        )

    except discord.Forbidden:
        await interaction.followup.send(
            "আমার Connect Permission নেই!",
            ephemeral=True
        )

    except Exception as e:
        print(f"Join error: {e}")
        await interaction.followup.send(
            "Join করতে সমস্যা হয়েছে।",
            ephemeral=True
        )


@bot.tree.command(name="leave", description="Leave voice channel")
async def leave(interaction: discord.Interaction):
    if interaction.guild is None:
        return await interaction.response.send_message(
            "Use this command inside a server.",
            ephemeral=True
        )

    vc = interaction.guild.voice_client

    if vc is None:
        return await interaction.response.send_message(
            "আমি কোনো Voice Channel-এ নেই!",
            ephemeral=True
        )

    await vc.disconnect()

    await interaction.response.send_message(
        "👋 CK JOD left the voice channel!",
        ephemeral=True
    )


@bot.tree.command(name="help", description="Show bot commands")
async def help_command(interaction: discord.Interaction):
    await interaction.response.send_message(
        "**🎵 CK JOD Commands**\n\n"
        "`/join` — Join Voice Channel\n"
        "`/leave` — Leave Voice Channel\n"
        "`/ping` — Check Bot Status\n"
        "`/help` — Show Commands",
        ephemeral=True
    )


if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN is missing!")

bot.run(TOKEN)
