import discord
import datetime
from discord.ext import tasks
import dotenv
import os
import random
global songIndex
global songs
songIndex = 0
dotenv.load_dotenv()
token=os.getenv("TOKEN")
UID = 781526988116197426
songChannelID = 1510423945747366050
intents = discord.Intents.default()
intents.message_content = True
intents.messages = True
intents.guilds = True
sotdTime = datetime.time(hour=14, minute=30, second=0, microsecond=0)
client = discord.Client(intents=intents)
songs = [i.split(",")[0] for i in open("playlist.csv").read().split("\n")]
songs = [i.split(":")[2] for i in songs[:-1]]
random.shuffle(songs)
print(sotdTime, datetime.datetime.now())
@tasks.loop(time=sotdTime)
async def getSongOfTheDay():
    global songIndex
    result = f"https://open.spotify.com/track/{songs[songIndex]}" 
    songIndex += 1
    channel = client.get_channel(songChannelID)
    if channel is not None:
        await channel.send(f"<@&{1510470725419405402}> Song of the day! \n{result}")
async def streamPing():
    await client.wait_until_ready()
    channel = client.get_channel(1510679323122860101)
    await channel.send("OHMYGOD MARI STREAM CHECK IT OUT: \n ")
@client.event
async def on_ready():
    getSongOfTheDay.start()
@client.event
async def on_message(message):
    if message.author.bot:
        return
    if message.author.id == UID:
        try:
            pass
        except discord.Forbidden:
            print("invalid permission")
        except discord.HTTPException as e:
            print(e)
        except Exception as e:
            print(e)
    print(message.author)
client.run(token)

