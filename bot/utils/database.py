import aiosqlite
import os

DB_PATH = "data/manusguard.db"

DB_PATH = "data/manusguard.db"

async def init_db():
    if not os.path.exists("data"):
        os.makedirs("data")
    async with aiosqlite.connect(DB_PATH) as db:
        # Settings table
        await db.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                guild_id INTEGER PRIMARY KEY,
                log_channel_id INTEGER,
                welcome_channel_id INTEGER,
                ticket_category_id INTEGER,
                ticket_log_channel_id INTEGER,
                music_volume INTEGER DEFAULT 50,
                modules_music_enabled BOOLEAN DEFAULT 1,
                modules_games_enabled BOOLEAN DEFAULT 1,
                modules_tickets_enabled BOOLEAN DEFAULT 1,
                welcome_message TEXT
            )
        """)
        
        # Invites table (cache)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS invites (
                guild_id INTEGER,
                inviter_id INTEGER,
                invited_id INTEGER,
                code TEXT,
                PRIMARY KEY (guild_id, invited_id)
            )
        """)
        
        # Tickets table
        await db.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                channel_id INTEGER PRIMARY KEY,
                guild_id INTEGER,
                user_id INTEGER,
                status TEXT DEFAULT 'open'
            )
        """)
        
        # Warnings table
        await db.execute("""
            CREATE TABLE IF NOT EXISTS warns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                guild_id INTEGER,
                user_id INTEGER,
                moderator_id INTEGER,
                reason TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        await db.commit()

async def get_connection():
    return await aiosqlite.connect(DB_PATH)
