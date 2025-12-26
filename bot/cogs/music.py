import discord
from discord.ext import commands
import wavelink
import os
from bot.utils.embeds import create_embed, error, success

class Music(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    async def connect_nodes(self):
        """Connect to Lavalink nodes."""
        await self.bot.wait_until_ready()
        
        uri = os.getenv("LAVALINK_URI", "http://localhost:2333")
        password = os.getenv("LAVALINK_PASSWORD", "youshallnotpass")
        
        nodes = [wavelink.Node(uri=uri, password=password)]
        await wavelink.NodePool.connect(client=self.bot, nodes=nodes)

    @commands.Cog.listener()
    async def on_ready(self):
        # We need to schedule the node connection
        self.bot.loop.create_task(self.connect_nodes())

    @commands.slash_command(description="Play a song")
    async def play(self, ctx, search: str):
        if not ctx.author.voice:
            return await ctx.respond("You need to be in a voice channel!", ephemeral=True)

        vc: wavelink.Player = ctx.voice_client
        if not vc:
            vc = await ctx.author.voice.channel.connect(cls=wavelink.Player)

        try:
            tracks = await wavelink.Playable.search(search)
            if not tracks:
                return await ctx.respond("No songs found.")
            
            track = tracks[0]
            await vc.queue.put_wait(track)
            
            if not vc.playing:
                await vc.play(vc.queue.get())
            
            await ctx.respond(embed=success("Added to Queue", f"**{track.title}** by {track.author}"))
        except Exception as e:
            await ctx.respond(embed=error("Error", str(e)))

    @commands.slash_command(description="Stop music")
    async def stop(self, ctx):
        if ctx.voice_client:
            await ctx.voice_client.disconnect()
            await ctx.respond("Stopped and disconnected.")

    @commands.slash_command(description="Skip song")
    async def skip(self, ctx):
        if ctx.voice_client and ctx.voice_client.playing:
            await ctx.voice_client.skip(force=True)
            await ctx.respond("Skipped.")

def setup(bot):
    bot.add_cog(Music(bot))
