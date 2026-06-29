import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

گرفتن توکن از محیط (Render / Railway / etc)
TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

فایل‌های تکی
PDF_MAP = {
'PDF1-1': 'BQACAgQAAxkBAAMdaiGOgWqf_NnUnPbBM3MlPtAFQQADLCYAAqDpEVGhwamUWm6hBDsE',
'PDF1-2': 'BQACAgQAAxkBAAMzaMFmLcud3poVWpCoBmxlmDGUQVIAAssYAAIokwlSoc4b8UGkjFQ2BA'
}

بسته‌های چندفایلی
MULTI_PDF_MAP = {
'PACK1': ['PDF1-1', 'PDF1-2']
}

/start handler
@bot.message_handler(commands=['start'])
def start_handler(message):
args = message.text.split()

if len(args) > 1:
content_id = args[1].upper()

if content_id in PDF_MAP:
markup = InlineKeyboardMarkup()
markup.add(InlineKeyboardButton("📥 دانلود فایل", callback_data=f'download_{content_id}'))
bot.send_message(
message.chat.id,
f"🔹 فایل «{content_id}» آماده‌ست:",
reply_markup=markup
)

elif content_id in MULTI_PDF_MAP:
markup = InlineKeyboardMarkup()
markup.add(InlineKeyboardButton("📦 دریافت بسته", callback_data=f'downloadpack_{content_id}'))
bot.send_message(
message.chat.id,
f"🔹 بسته «{content_id}» آماده‌ست:",
reply_markup=markup
)

else:
bot.send_message(message.chat.id, "❌ چیزی پیدا نشد.")

else:
bot.send_message(
message.chat.id,
"سلام 👋\nمثال:\n/start PDF1-1"
)

گرفتن فایل و دادن file_id
@bot.message_handler(content_types=['document', 'video', 'audio', 'photo'])
def file_handler(message):

file_id = None

if message.document:
file_id = message.document.file_id
elif message.video:
file_id = message.video.file_id
elif message.audio:
file_id = message.audio.file_id
elif message.photo:
file_id = message.photo[-1].file_id

if file_id:
bot.send_message(
message.chat.id,
f"✅ File ID:\n{file_id}",
parse_mode='Markdown'
)

ارسال فایل با تایپ کردن file_id
@bot.message_handler(func=lambda message: True)
def send_by_file_id(message):

text = message.text.strip()

# جلوگیری از تداخل با دستورها
if text.startswith('/'):
return

try:
bot.send_document(message.chat.id, text)
except:
pass

دکمه‌ها
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):

if call.data.startswith("download_"):
content_id = call.data.split("_")[1]
file_id = PDF_MAP.get(content_id)

if file_id:
bot.send_document(call.message.chat.id, file_id)

elif call.data.startswith("downloadpack_"):
pack_id = call.data.split("_")[1]

for key in MULTI_PDF_MAP.get(pack_id, []):
file_id = PDF_MAP.get(key)
if file_id:
bot.send_document(call.message.chat.id, file_id)

bot.polling()