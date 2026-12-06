# this file has commands for spamming czech meme music and video of epstien dancing


import discord
from discord.ext.commands import *
from discord.ext import commands
import asyncio

class Video(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def m1(self, ctx):
        try:
            await ctx.message.delete()
        except:
            pass
        while True:
            try:
                await ctx.send("https://www.youtube.com/watch?v=DK2GRfpnm7k&list=RDDK2GRfpnm7k&start_radio=1")
                print("BLUE BANDZ sent")
            except Exception as e:
                print(f"failed to send music: {e}")
            await asyncio.sleep(1)

    @commands.command()
    async def m2(self,ctx):
        try:
            await ctx.message.delete()
        except:
            pass
        while True:
            try:
                await ctx.send("https://www.youtube.com/watch?v=Wd8LmGIjojI&list=RDWd8LmGIjojI&start_radio=1")
                print("VYPECKY sent")
            except Exception as e:
                print(f"failed to send music: {e}")
            await asyncio.sleep(1)

    @commands.command()
    async def m3(self,ctx):
        try:
            await ctx.message.delete()
        except:
            pass
        while True:
            try:
                await ctx.send("https://www.youtube.com/watch?v=vb9ImZ_9akg&list=RDGMEMHDXYb1_DDSgDsobPsOFxpA&index=16")
                print("FACEBOOK CREW MIXX sent")
            except Exception as e:
                print(f"failed to send music: {e}")
            await asyncio.sleep(1)

    @commands.command()
    async def v1(self, ctx):
        try:
            await ctx.message.delete()
        except:
            pass
        while True:
            try:
                await ctx.send("https://cdn.discordapp.com/attachments/1467480445586509937/1467873798757023937/K7KelLL.mov?ex=6981f781&is=6980a601&hm=3d0e1b11a5c412373e2c8853ef682c7bf41efd1d3b41042e656428d3695fe068&")
                print("video sent")
            except Exception as e:
                print(f"failed to send video: {e}")
            await asyncio.sleep(1)

async def setup(bot):
    await bot.add_cog(Video(bot))
