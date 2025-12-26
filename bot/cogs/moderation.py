import discord
from discord.ext import commands
from bot.utils.embeds import success, error, warning
from bot.utils.database import get_connection
import datetime

class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    async def log_action(self, guild, action, user, moderator, reason):
        # Placeholder for logging logic to channel
        # Would fetch log channel from DB
        pass

    @commands.slash_command(description="Ban a member")
    @commands.has_permissions(ban_members=True)
    async def ban(self, ctx, member: discord.Member, reason: str = "No reason provided"):
        try:
            await member.ban(reason=reason)
            embed = success("Banned", f"{member.mention} has been banned.\nReason: {reason}")
            await ctx.respond(embed=embed)
            # DM the user
            try:
                await member.send(embed=warning("You were banned", f"Server: {ctx.guild.name}\nReason: {reason}"))
            except:
                pass
        except Exception as e:
            await ctx.respond(embed=error("Error", str(e)), ephemeral=True)

    @commands.slash_command(description="Kick a member")
    @commands.has_permissions(kick_members=True)
    async def kick(self, ctx, member: discord.Member, reason: str = "No reason provided"):
        try:
            await member.kick(reason=reason)
            embed = success("Kicked", f"{member.mention} has been kicked.\nReason: {reason}")
            await ctx.respond(embed=embed)
        except Exception as e:
            await ctx.respond(embed=error("Error", str(e)), ephemeral=True)

    @commands.slash_command(description="Timeout a member")
    @commands.has_permissions(moderate_members=True)
    async def timeout(self, ctx, member: discord.Member, minutes: int, reason: str = "No reason provided"):
        try:
            duration = datetime.timedelta(minutes=minutes)
            await member.timeout_for(duration, reason=reason)
            embed = success("Timeout", f"{member.mention} has been timed out for {minutes} minutes.\nReason: {reason}")
            await ctx.respond(embed=embed)
        except Exception as e:
             await ctx.respond(embed=error("Error", str(e)), ephemeral=True)

    @commands.slash_command(description="Clear messages")
    @commands.has_permissions(manage_messages=True)
    async def clear(self, ctx, amount: int):
        await ctx.channel.purge(limit=amount)
        await ctx.respond(embed=success("Cleared", f"Deleted {amount} messages."), ephemeral=True)

    @commands.slash_command(description="Warn a member")
    @commands.has_permissions(moderate_members=True)
    async def warn(self, ctx, member: discord.Member, reason: str):
        async with await get_connection() as db:
            await db.execute("INSERT INTO warns (guild_id, user_id, moderator_id, reason) VALUES (?, ?, ?, ?)", 
                             (ctx.guild.id, member.id, ctx.author.id, reason))
            await db.commit()
        
        await ctx.respond(embed=success("Warned", f"{member.mention} has been warned.\nReason: {reason}"))
        try:
            await member.send(embed=warning("You were warned", f"Server: {ctx.guild.name}\nReason: {reason}"))
        except:
            pass

def setup(bot):
    bot.add_cog(Moderation(bot))
