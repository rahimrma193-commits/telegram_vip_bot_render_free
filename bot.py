import telebot
from telebot import types
import os
from flask import Flask
import threading

# إعدادات البوت
BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = int(os.environ.get("ADMIN_ID"))
VIP_INVITE_LINK = os.environ.get("VIP_INVITE_LINK")

bot = telebot.TeleBot(BOT_TOKEN)

WELCOME_MESSAGE = """
🎓 أهلاً وسهلاً بك في قناتنا الاحترافية لتداول العملات الرقمية!

هنا، ستجد بيئة مثالية لتطوير مهاراتك التداولية والاستثمارية، مدعومة بأدوات تحليل متقدمة واستراتيجيات مثبتة ومربحة.

📈 ماذا نقدم لك:
- إشارات تداول دقيقة مبنية على التحليل الفني والأساسي.
- أدوات احترافية لتحليل الأسواق ومتابعة الفرص.
- توجيه مباشر وإجابات على جميع استفساراتك.
- مجتمع متفاعل من المتداولين الطموحين لمشاركة الخبرات والمعرفة.

💳 سعر الاشتراك: 200$ فقط / مدى الحياة.

للانضمام، اختر طريقة الدفع المناسبة لك من الأزرار أدناه، ثم أرسل إثبات الدفع ليتم إضافتك فوراً إلى قناة VIP الخاصة بنا.

🌟 نتطلع لمرافقتك في رحلتك نحو الاحتراف والنجاح في عالم العملات الرقمية!
"""

payments = {
    "paypal": "💳 الدفع عبر PayPal\n📧 mimoucanadien01@gmail.com",
    "baridi": "📱 الدفع عبر BaridiMob\n💳 00799999001806537421",
    "usdt": "💸 الدفع عبر USDT BEP20 (BSC)\n0x1aaa53596e4a3fc411bdf5c8c9c315b2253bcbda"
}

def payment_buttons():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("💳 PayPal", callback_data="paypal"))
    markup.add(types.InlineKeyboardButton("📱 BaridiMob", callback_data="baridi"))
    markup.add(types.InlineKeyboardButton("💸 USDT", callback_data="usdt"))
    markup.add(types.InlineKeyboardButton("📨 إرسال إثبات الدفع", callback_data="proof"))
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, WELCOME_MESSAGE, reply_markup=payment_buttons())

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data in payments:
        bot.send_message(call.message.chat.id, payments[call.data])
    elif call.data == "proof":
        bot.send_message(call.message.chat.id, "📨 أرسل إثبات الدفع الآن (صورة أو نص)")
    bot.answer_callback_query(call.id)

@bot.message_handler(content_types=['photo', 'text'])
def proof_handler(message):
    bot.send_message(ADMIN_ID, f"📌 إثبات الدفع من: {message.from_user.username or message.from_user.first_name}\n\n{message.text or 'صورة مرفقة'}")
    bot.send_message(message.chat.id, f"✅ تم استلام إثبات الدفع. سيتم إضافتك إلى قناة VIP: {VIP_INVITE_LINK}")

# ---- Flask لتجاوز مشكلة Port في Render Free Plan ----
app = Flask(__name__)

@app.route("/")
def index():
    return "بوت Telegram يعمل بنجاح!"

# تشغيل البوت في Thread منفصل
threading.Thread(target=bot.infinity_polling, daemon=True).start()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
