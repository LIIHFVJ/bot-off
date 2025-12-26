import discord
from datetime import datetime

# Default color (Purple)
DEFAULT_COLOR = 0x9b59b6

def success(title: str, description: str) -> discord.Embed:
    return create_embed(title, description, color=0x2ecc71)  # Green

def error(title: str, description: str) -> discord.Embed:
    return create_embed(title, description, color=0xe74c3c)  # Red

def warning(title: str, description: str) -> discord.Embed:
    return create_embed(title, description, color=0xf1c40f)  # Yellow

def create_embed(title: str, description: str, color: int = DEFAULT_COLOR, footer_text: str = None) -> discord.Embed:
    """
    Creates a standardized embed with a sidebar color.
    """
    embed = discord.Embed(
        title=title,
        description=description,
        color=color,
        timestamp=datetime.utcnow()
    )
    if footer_text:
        embed.set_footer(text=footer_text)
    else:
        embed.set_footer(text="ManusGuard Bot")
    
    return embed
