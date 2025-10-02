import discord
from discord.ext import commands
import random
import os  # TOKEN access er jonno

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# --- Allowed IDs for file/link reactions ---
special_user_ids = [1294350787698229362, 1215988391066468424, 1395318317547520070]

# --- On Ready ---
@bot.event
async def on_ready():
    print(f"{bot.user} is now online!")

# --- On Message ---
@bot.event
async def on_message(message: discord.Message):
    if message.author == bot.user:
        return

    msg_lower = message.content.lower()

    # ✅ 1. Simple "hi"
    if msg_lower.startswith("hi"):
        await message.channel.send(f"Hi {message.author.mention} 👋")

    # ✅ 2. Bot Mention Handling
    if bot.user.mentioned_in(message):
        mention_count = len(message.mentions)

        # If asked name
        if "tomar name ki" in msg_lower or "your name" in msg_lower:
            await message.channel.send("Amar name Jonny Sing 😎")

        # If asked developer
        elif "what your developer" in msg_lower or "who is your developer" in msg_lower:
            await message.channel.send("Amar developer holo @EXE TOMI 💻✨")

        # If too many mentions
        elif mention_count >= 10:
            await message.channel.send(f"{message.author.mention} bhai beshi mention diso 🤣🫵")
        elif mention_count >= 3:
            for user in message.mentions:
                await message.channel.send(
                    f"{user.mention}, apnake bar bar mention diche. Doya kore reply din 🙏"
                )
        else:
            await message.channel.send("What? 🤔")

    # ✅ 3. Auto reaction for links/files (only special IDs)
    if message.author.id in special_user_ids:
        if any(x in msg_lower for x in ["http://", "https://", ".com", ".net", ".org"]):
            await message.add_reaction("✅")
            await message.add_reaction("🔥")
        if message.attachments:
            await message.add_reaction("📂")
            await message.add_reaction("👍")

    await bot.process_commands(message)

# --- Fun Commands ---
@bot.command()
async def joke(ctx):
    jokes = [
        "Why don’t skeletons fight each other? They don’t have the guts. 😂",
        "What do you call fake spaghetti? An impasta! 🍝"
    ]
    await ctx.send(random.choice(jokes))

@bot.command()
async def dice(ctx):
    await ctx.send(f"🎲 You rolled: {random.randint(1, 6)}")

@bot.command()
async def coin(ctx):
    await ctx.send(random.choice(["🪙 Heads", "🪙 Tails"]))

@bot.command()
async def say(ctx, *, text):
    await ctx.send(text)

# --- Run Bot with TOKEN from environment variable ---
bot.run(os.getenv("TOKEN"))
