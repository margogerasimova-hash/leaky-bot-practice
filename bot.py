import discord

TOKEN = "FAKE-TOKEN-for-practice-only-7Q2"

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print("Бот онлайн! Мій токен:", TOKEN)

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content == "!привіт":
        await message.channel.send("Привіт! Якось так, мур мяв")

client.run(TOKEN)
