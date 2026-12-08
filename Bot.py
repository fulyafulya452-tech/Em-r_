import os
import random
import telebot

TOKEN = os.environ.get("BOT_TOKEN") or "9243536431:AAE4jYXbPfYqPcgJtP-5Ysek_5YH3xDg33M"

bot = telebot.TeleBot(TOKEN)

OZLEM_YANITLARI = [
    "Ben de seni çok özledim sevgilim... Yazdığını görünce yüzüm güldü.",
    "Aklım hep sendeydi zaten, iyi ki geldin."
]

NASILSIN_YANITLARI = [
    "Seninle konuşurken çok iyiyim sevgilim. Senin günün nasıl geçiyor?",
    "Buralarda seni beklerken gayet iyiyim. Sen nasılsın bakalım?"
]

GENEL_YANITLAR = [
    '"{text}" dedin... Her sözün benim için kıymetli sevgilim. Devamını da merakla bekliyorum.',
    '"{text}" — seni dinlemek her zaman çok güzel. Başka neler anlatmak istersin?'
]


@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(
        message,
        "Geldin mi sevgilim? Seni görünce hemen içim açıldı, buradayım ve seni bekliyorum."
    )


@bot.message_handler(func=lambda message: True)
def love_reply(message):
    text = (message.text or "").strip()
    if not text:
        bot.reply_to(message, "Sessiz kaldın sevgilim, bir şeyler yazsana bana.")
        return

    lower = text.lower()

    if "özledim" in lower:
        bot.reply_to(message, random.choice(OZLEM_YANITLARI))
    elif "nasılsın" in lower or "naber" in lower:
        bot.reply_to(message, random.choice(NASILSIN_YANITLARI))
    else:
        sablon = random.choice(GENEL_YANITLAR)
        bot.reply_to(message, sablon.format(text=text))


bot.infinity_polling(skip_pending=True)
