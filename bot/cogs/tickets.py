import discord
from discord.ext import commands
from discord.ui import View, Button
from bot.utils.embeds import create_embed, success
from bot.utils.database import get_connection
import io

class TicketView(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Create Ticket", style=discord.ButtonStyle.primary, emoji="📩", custom_id="ticket_create")
    async def create_callback(self, button, interaction):
        guild = interaction.guild
        user = interaction.user
        
        # Logic to create channel
        # Check if already has ticket (optional)
        
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            user: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }
        
        category = discord.utils.get(guild.categories, name="Tickets") # Fallback
        # Should get category from DB
        
        channel = await guild.create_text_channel(
            name=f"ticket-{user.name}",
            overwrites=overwrites,
            category=category
        )
        
        # Save to DB
        async with await get_connection() as db:
            await db.execute("INSERT INTO tickets (channel_id, guild_id, user_id) VALUES (?, ?, ?)", 
                             (channel.id, guild.id, user.id))
            await db.commit()

        await interaction.response.send_message(f"Ticket created: {channel.mention}", ephemeral=True)
        
        # Send controls to new channel
        embed = create_embed("Ticket", f"Support will be with you shortly {user.mention}.\nUse the button below to close.", footer_text="Support System")
        await channel.send(embed=embed, view=TicketControlView())

class TicketControlView(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Close Ticket", style=discord.ButtonStyle.danger, emoji="🔒", custom_id="ticket_close")
    async def close_callback(self, button, interaction):
        await interaction.response.send_message("Closing ticket in 5 seconds...")
        
        # Logic to save transcript
        messages = [f"{m.author.name}: {m.content}" async for m in interaction.channel.history(limit=None, oldest_first=True)]
        transcript = "\n".join(messages)
        file = discord.File(io.StringIO(transcript), filename=f"transcript-{interaction.channel.name}.txt")
        
        # Send transcript to log channel (TODO: Get log channel from DB)
        
        await interaction.channel.delete()

class Tickets(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.slash_command(name="ticket_setup")
    @commands.has_permissions(administrator=True)
    async def ticket_setup(self, ctx):
        embed = create_embed(
            title="Support Tickets",
            description="Click the button below to open a ticket.",
            color=0x3498db
        )
        await ctx.channel.send(embed=embed, view=TicketView())
        await ctx.respond("Ticket system initialized!", ephemeral=True)

    @commands.Cog.listener()
    async def on_ready(self):
        self.bot.add_view(TicketView())
        self.bot.add_view(TicketControlView())

def setup(bot):
    bot.add_cog(Tickets(bot))
