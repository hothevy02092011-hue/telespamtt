from telethon import TelegramClient, events
import asyncio
import random
import time
import json
import os

# API Telegram của bạn
api_id = 39851269
api_hash = "c6540109a039a17d3ac3eb99e0f66536"

client = TelegramClient("session", api_id, api_hash)

MESSAGES_FILE = "messages.json"

DEFAULT_MESSAGES = [
    "k bt bnh tt r ta",
    "nay cố tt đến đêm",
    "ae chán nhau đê",
    "moá căng vãi",
    "tt đi ae ơi trễ r",
    "còn ai thức k ta",
    "k tt mai hối hận đó",
    "thôi cố lên ae",
    "lười vcl mà vẫn phải tt",
    "ai tt r rep mk coi",
    "mấy h r mà chưa tt vậy",
    "ngủ sau đi tt trước",
    "tt xong r ngủ ngon",
    "ae ơi dậy tt đi",
    "k bt sao lười thế",
    "căng thật sự luôn",
    "thôi kệ cố tt thêm tí",
    "mai ktra mà giờ này còn chưa tt",
    "ae học đến đâu r",
    "mệt vãi mà vẫn phải cố",
    "k muốn tt tí nào luôn",
    "ráng lên còn tí nữa thôi",
    "tt mà buồn ngủ quá trời",
    "ai đang tt k hay ngủ hết r",
    "thức mà k tt thì phí",
    "mk tt r ae chưa",
    "lúc này mà lướt đt thì xong",
    "bỏ đt xuống tt đi ae",
    "buồn ngủ vcl nhưng thôi cố",
    "mai thi r mà đêm nay k tt thì chết",
    "coi tiktok hoài tt hồi nào",
    "ae ơi tỉnh dậy tt đi",
    "nản lắm r mà vẫn phải học",
    "tt tí thôi cũng đc hơn k tt",
    "k hiểu bài mà k chịu tt",
    "ngồi tt mà mắt cứ díp lại",
    "thôi rep cái rồi tt tiếp",
    "căng đầu vcl luôn",
    "đọc mãi k vô đầu tí nào",
    "ae tt phần nào r ta",
    "học bài vô k ae hay quên hết",
    "tt xong mà vẫn lo quá",
    "còn mấy phần nữa mà chưa tt",
    "k ngờ nhiều bài thế này",
    "thôi nghỉ tí rồi tt tiếp",
    "ae cố lên gần xong r",
    "tt xong cái này r nghỉ",
    "đêm nay tt xuyên đêm thôi",
    "k biết mai có qua k nữa",
    "cố đi ae mai thi r",
    "học mãi mà vẫn thấy thiếu",
    "tt thôi đừng có lo nhiều",
    "lo vcl mà vẫn k chịu tt",
    "ae ngủ r à mk còn tt đây",
    "buồn ngủ muốn chết mà vẫn phải thức",
    "k muốn học mà k học k đc",
    "thôi kệ tới đâu hay tới đó",
    "mai thi xong r nghỉ bù",
    "ae rep đi cho đỡ buồn",
    "tt một mình chán vcl",
]

def save_db(db):
    with open(MESSAGES_FILE, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)

def load_db():
    if os.path.exists(MESSAGES_FILE):
        with open(MESSAGES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def get_msgs(db, chat_id):
    key = str(chat_id)
    if key not in db:
        db[key] = list(DEFAULT_MESSAGES)
        save_db(db)
    return db[key]

messages_db = load_db()
delay_db = {}
delete_db = {}
DEFAULT_DELAY = 6
DEFAULT_DELETE = 3
spam_tasks = {}
last_checktt = {}


async def spam(chat_id):
    while True:
        try:
            msgs = get_msgs(messages_db, chat_id)
            if not msgs:
                await asyncio.sleep(5)
                continue
            msg = random.choice(msgs)
            sent = await client.send_message(chat_id, msg)
            print(f"[{chat_id}] Gửi: {msg}")
            delay = delay_db.get(chat_id, DEFAULT_DELAY)
            delete_after = delete_db.get(chat_id, DEFAULT_DELETE)
            if delete_after > 0:
                await asyncio.sleep(delete_after)
                await client.delete_messages(chat_id, sent.id)
                print(f"[{chat_id}] Xoá sau {delete_after}s")
                await asyncio.sleep(max(0, delay - delete_after))
            else:
                await asyncio.sleep(delay)
        except Exception as e:
            print(f"[{chat_id}] Lỗi: {e}")
            await asyncio.sleep(5)


@client.on(events.NewMessage(pattern=r"^\.on$", outgoing=True))
async def on(event):
    cid = event.chat_id
    if cid not in spam_tasks or spam_tasks[cid].done():
        spam_tasks[cid] = asyncio.create_task(spam(cid))
        msgs = get_msgs(messages_db, cid)
        await event.edit(f"✅ Spam ON — nhóm này có {len(msgs)} tin nhắn")

@client.on(events.NewMessage(pattern=r"^\.off$", outgoing=True))
async def off(event):
    cid = event.chat_id
    if cid in spam_tasks and not spam_tasks[cid].done():
        spam_tasks[cid].cancel()
        del spam_tasks[cid]
        await event.edit("🛑 Spam OFF")
    else:
        await event.edit("⚠️ Spam chưa bật ở nhóm này")

@client.on(events.NewMessage(pattern=r"^\.checktt$", outgoing=True))
async def checktt(event):
    cid = event.chat_id
    now = time.time()
    elapsed = now - last_checktt.get(cid, 0)
    cooldown = 3600
    if elapsed < cooldown:
        con_lai = int(cooldown - elapsed)
        await event.edit(f"⏳ Còn {con_lai//60} phút {con_lai%60} giây nữa mới gửi được.")
        return
    checktt_msgs = [
        "ae tt chưa, check thử coi nào",
        "điểm danh cái nào, ai tt r thì rep",
        "check tt nào ae ơi, ai còn thức k",
        "báo cáo tình hình tt đi ae",
        "mấy ae tt đến đâu r, share tiến độ coi",
        "ai tt r rep 1, chưa tt rep 0",
        "roll call nào ae, tt hết chưa",
    ]
    msg = random.choice(checktt_msgs)
    await event.edit(msg)
    last_checktt[cid] = now

@client.on(events.NewMessage(pattern=r"^\.delay (\d+)$", outgoing=True))
async def set_delay(event):
    cid = event.chat_id
    delay_db[cid] = int(event.pattern_match.group(1))
    await event.edit(f"⏱ Delay nhóm này: {delay_db[cid]} giây")

@client.on(events.NewMessage(pattern=r"^\.del (\d+)$", outgoing=True))
async def set_delete(event):
    cid = event.chat_id
    delete_db[cid] = int(event.pattern_match.group(1))
    await event.edit("🗑 Tự xoá: TẮT" if delete_db[cid] == 0 else f"🗑 Tự xoá sau {delete_db[cid]}s")

@client.on(events.NewMessage(pattern=r"^\.add (.+)$", outgoing=True))
async def add_msg(event):
    cid = event.chat_id
    new_msg = event.pattern_match.group(1).strip()
    msgs = get_msgs(messages_db, cid)
    msgs.append(new_msg)
    save_db(messages_db)
    await event.edit(f"✅ Đã thêm: {new_msg}\n📝 Nhóm này có {len(msgs)} tin nhắn")

@client.on(events.NewMessage(pattern=r"^\.remove (\d+)$", outgoing=True))
async def remove_msg(event):
    cid = event.chat_id
    msgs = get_msgs(messages_db, cid)
    idx = int(event.pattern_match.group(1)) - 1
    if 0 <= idx < len(msgs):
        removed = msgs.pop(idx)
        save_db(messages_db)
        await event.edit(f"🗑 Đã xoá #{idx+1}: {removed}\n📝 Còn: {len(msgs)} tin nhắn")
    else:
        await event.edit(f"❌ Không hợp lệ! Nhóm này có {len(msgs)} tin nhắn.")

@client.on(events.NewMessage(pattern=r"^\.list$", outgoing=True))
async def list_msgs(event):
    cid = event.chat_id
    msgs = get_msgs(messages_db, cid)
    if not msgs:
        await event.edit("📭 Danh sách nhóm này đang trống!")
        return
    lines = [f"{i+1}. {m}" for i, m in enumerate(msgs)]
    text = "📋 **Danh sách tin nhắn nhóm này:**\n" + "\n".join(lines)
    await event.edit(text[:4000] + "\n..." if len(text) > 4000 else text)

@client.on(events.NewMessage(pattern=r"^\.clear$", outgoing=True))
async def clear_msgs(event):
    cid = event.chat_id
    messages_db[str(cid)] = []
    save_db(messages_db)
    await event.edit("🧹 Đã xoá toàn bộ danh sách nhóm này!")

@client.on(events.NewMessage(pattern=r"^\.reset$", outgoing=True))
async def reset_msgs(event):
    cid = event.chat_id
    messages_db[str(cid)] = list(DEFAULT_MESSAGES)
    save_db(messages_db)
    await event.edit(f"♻️ Đã reset về {len(DEFAULT_MESSAGES)} tin nhắn mặc định!")

@client.on(events.NewMessage(pattern=r"^\.status$", outgoing=True))
async def status(event):
    cid = event.chat_id
    trang_thai = "🟢 ON" if cid in spam_tasks and not spam_tasks[cid].done() else "🔴 OFF"
    delay = delay_db.get(cid, DEFAULT_DELAY)
    delete_after = delete_db.get(cid, DEFAULT_DELETE)
    xoa = f"{delete_after}s" if delete_after > 0 else "Tắt"
    msgs = get_msgs(messages_db, cid)
    await event.edit(
        f"📋 **Trạng thái nhóm này:**\n"
        f"• Spam: {trang_thai}\n"
        f"• Delay: {delay}s\n"
        f"• Tự xoá: {xoa}\n"
        f"• Số tin nhắn: {len(msgs)}\n\n"
        f"📌 Gõ `.help` để xem lệnh"
    )

@client.on(events.NewMessage(pattern=r"^\.help$", outgoing=True))
async def help_cmd(event):
    await event.edit(
        "📖 **HƯỚNG DẪN LỆNH BOT**\n"
        "_(mỗi nhóm hoạt động độc lập)_\n\n"
        "🟢 **Bật / Tắt spam:**\n"
        "• `.on` — bật spam nhóm này\n"
        "• `.off` — tắt spam nhóm này\n\n"
        "⏱ **Chỉnh thời gian (riêng nhóm):**\n"
        "• `.delay 10` — delay giữa các lần gửi\n"
        "• `.del 5` — tự xoá sau N giây (`.del 0` = tắt)\n\n"
        "📝 **Quản lý tin nhắn (riêng nhóm):**\n"
        "• `.add <câu>` — thêm tin nhắn\n"
        "• `.remove <số>` — xoá tin theo số thứ tự\n"
        "• `.list` — xem danh sách nhóm này\n"
        "• `.clear` — xoá sạch danh sách\n"
        "• `.reset` — khôi phục danh sách mặc định\n\n"
        "📊 **Tiện ích:**\n"
        "• `.checktt` — check TT (1 lần/tiếng/nhóm)\n"
        "• `.status` — xem trạng thái nhóm này\n"
        "• `.help` — xem hướng dẫn"
    )


print("Bot đang chạy — mỗi nhóm có list tin nhắn riêng!")

client.start(password=lambda: input("Nhập mật khẩu 2 bước: "))
client.run_until_disconnected()
