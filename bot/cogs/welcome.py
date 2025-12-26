import discord
from discord.ext import commands
from bot.utils.embeds import create_embed
from bot.utils.database import get_connection

class Welcome(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.invite_cache = {}

    @commands.Cog.listener()
    async def on_ready(self):
        for guild in self.bot.guilds:
            try:
                self.invite_cache[guild.id] = await guild.invites()
            except:
                pass

    def find_inviter(self, guild_id, new_invites):
        # Compare old cache with new invites
        old_invites = self.invite_cache.get(guild_id, [])
        for invite in new_invites:
            for old_invite in old_invites:
                if invite.code == old_invite.code and invite.uses > old_invite.uses:
                    return invite.inviter
        return None

    @commands.Cog.listener()
    async def on_member_join(self, member):
        guild = member.guild
        inviter = None
        
        try:
            new_invites = await guild.invites()
            inviter = self.find_inviter(guild.id, new_invites)
            self.invite_cache[guild.id] = new_invites
        except:
            pass

        # Fetch Welcome Channel from DB
        async with await get_connection() as db:
            async with db.execute("SELECT welcome_channel_id FROM settings WHERE guild_id = ?", (guild.id,)) as cursor:
                row = await cursor.fetchone()
                if row and row[0]:
                    channel = guild.get_channel(row[0])
                    if channel:
                        inviter_text = f"Invited by: {inviter.mention}" if inviter else "I don't know who invited you."
                        description = f"Welcome {member.mention} to **{guild.name}**!\nYou are member #{guild.member_count}.\n\nPlease check #rules.\n{inviter_text}"
                        
                        embed = create_embed(
                            title="Welcome!",
                            description=description,
                            color=0x9b59b6, # Purple
                            footer_text=f"User ID: {member.id}"
                        )
                        embed.set_thumbnail(url=member.display_avatar.url)
                        await channel.send(embed=embed)

    @commands.Cog.listener()
    async def on_member_remove(self, member):
        # Optional: Leave message
        pass

def setup(bot):
    bot.add_cog(Welcome(bot))
