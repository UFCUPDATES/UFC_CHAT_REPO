from pyrogram import filters
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup

from ChatBot import app
from ChatBot.database import get_chats


@app.on_message(filters.command("stats"))
async def stats(client: app, message: Message):
    data = await get_chats()
    total_users = len(data["users"])
    total_chats = len(data["chats"])

    await message.reply_text(
        f"""**✮ {(await client.get_me()).first_name}  ʙᴏᴛ sᴛᴀᴛs :**\n
**:⧽ ᴜsᴇʀs :** {total_users}
**:⧽ ɢʀᴏᴜᴘs :** {total_chats}""",
        reply_markup=InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton("ᴀᴅᴅ ᴍᴇ", url="https://t.me/TamannaMusic_Bot?start=_tgr_y3M6oCw3NDdl"),
                    InlineKeyboardButton("ᴜᴘᴅᴀᴛᴇs", url="https://t.me/UFC_UPDATES"),
                ]
            ]
        )
    )
