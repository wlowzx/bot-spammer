import discord
import os

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

GIF_LINK = "https://media.giphy.com/media/KA3od9qKkvUQ0/giphy.gif"

@client.event
async def on_ready():
    print(f"{client.user} aktif!")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content.startswith("!report"):
        parts = message.content.split()

        if len(parts) < 2:
            await message.channel.send("Kullanıcı ID girmen lazım.")
            return

        try:
            user_id = int(parts[1])
            user = await client.fetch_user(user_id)

            # BAN
            await message.guild.ban(user, reason="Report komutu ile banlandı")

            # EMBED
            embed = discord.Embed(
                description=f"✅ {user} başarıyla banlandı!",
                color=discord.Color.dark_red()
            )

            embed.set_image(url=GIF_LINK)

            await message.channel.send(embed=embed)

        except Exception as e:
            print("Hata:", e)
            await message.channel.send("❌ Ban atılamadı.")

TOKEN = os.getenv("TOKEN")

if not TOKEN:
    raise ValueError("TOKEN bulunamadı!")

client.run(TOKEN)