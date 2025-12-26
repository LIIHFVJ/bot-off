import discord
from discord.ext import commands
from discord.ui import View, Button, Select, Modal, InputText
from bot.utils.embeds import create_embed, success, error
import aiosqlite

class DashboardView(View):
    def __init__(self):
        super().__init__(timeout=None) # Persistent view

    @discord.ui.button(label="Settings", style=discord.ButtonStyle.primary, emoji="⚙️", custom_id="dash_settings")
    async def settings_callback(self, button, interaction):
        await interaction.response.send_modal(SettingsModal())

    @discord.ui.button(label="Modules", style=discord.ButtonStyle.secondary, emoji="🧩", custom_id="dash_modules")
    async def modules_callback(self, button, interaction):
        await interaction.response.send_message("Modules settings coming soon!", ephemeral=True)

    @discord.ui.button(label="Refresh Stats", style=discord.ButtonStyle.success, emoji="🔄", custom_id="dash_refresh")
    async def refresh_callback(self, button, interaction):
         await interaction.response.send_message("Stats refreshed!", ephemeral=True)

class SettingsModal(Modal):
    def __init__(self):
        super().__init__(title="General Settings")
        
        self.add_item(InputText(label="Log Channel ID", required=False, placeholder="Enter Channel ID"))
        self.add_item(InputText(label="Welcome Channel ID", required=False, placeholder="Enter Channel ID"))

    async def callback(self, interaction: discord.Interaction):
        # Here we would save to DB
        log_channel = self.children[0].value
        welcome_channel = self.children[1].value
        
        # Placeholder for DB update logic
        await interaction.response.send_message(f"Settings updated! Log: {log_channel}, Welcome: {welcome_channel}", ephemeral=True)

class Dashboard(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.slash_command(name="dashboard", description="Setup the admin dashboard")
    @commands.has_permissions(administrator=True)
    async def dashboard_setup(self, ctx):
        embed = create_embed(
            title="ManusGuard Control Panel",
            description="Use the buttons below to configure the bot settings and modules.",
            color=0x2c3e50,
            footer_text="Admin Only"
        )
        await ctx.respond("Dashboard created!", ephemeral=True)
        await ctx.channel.send(embed=embed, view=DashboardView())

    @commands.Cog.listener()
    async def on_ready(self):
        # Register persistent view for listening
        self.bot.add_view(DashboardView())

def setup(bot):
    bot.add_cog(Dashboard(bot))
