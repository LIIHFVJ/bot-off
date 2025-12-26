import discord
from discord.ext import commands
import random
from bot.utils.embeds import create_embed

class Games(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.slash_command(description="Roll a dice")
    async def dice(self, ctx):
        result = random.randint(1, 6)
        await ctx.respond(f"🎲 You rolled a **{result}**!")

    @commands.slash_command(description="Get a random fact")
    async def fact(self, ctx):
        facts = [
            "Honey never spoils.",
            "Bananas are berries, but strawberries are not.",
            "Octopuses have three hearts."
        ]
        await ctx.respond(f"💡 **Fact:** {random.choice(facts)}")

    @commands.slash_command(description="Play Tic Tac Toe")
    async def tictactoe(self, ctx, opponent: discord.Member):
        await ctx.respond(f"Tic Tac Toe challenge sent to {opponent.mention}! (Feature simplified for demo)")

def setup(bot):
    bot.add_cog(Games(bot))
