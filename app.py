from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# ============================================================
#  AYARLAR
# ============================================================
TOKEN   = os.environ.get("TOKEN", "8201748036:AAEj5gebos87wLOFJY6rXBjsEYJkSv8P9d4")
CHAT_ID = os.environ.get("CHAT_ID", "1527977853")

def telegram_gonder(mesaj):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    grafik_sembol = mesaj.get("sembol", "")
    grafik_url = f"https://www.tradingview.com/chart/?symbol=BIST%3A{grafik_sembol}"
    app_url = f"tradingview://chart/?symbol=BIST%3A{grafik_sembol}"

    metin = (
        f"✨ *canxsupertrade* ✨\n\n"
        f"📝 Hisse İsmi: *{mesaj.get('sembol', '')}*\n"
        f"⏳ Zaman Dilimi: {mesaj.get('zaman_dilimi', 'D')}\n"
        f"🪄 Sinyal: {mesaj.get('sinyal', '')}\n"
        f"🎯 Bilgi: {mesaj.get('bilgi', '')}\n"
        f"💰 Fiyat: {mesaj.get('fiyat', '')} ₺\n"
        f"🕐 Zaman: {mesaj.get('zaman', '')}\n\n"
        f"⚠️ _Yatırım tavsiyesi değildir._"
    )

    inline_keyboard = {
        "inline_keyboard": [[
            {"text": "📊 Grafiğe Git", "url": app_url},
            {"text": "🌐 Tarayıcıda Aç", "url": grafik_url}
        ]]
    }

    import json
    data = {
        "chat_id": CHAT_ID,
        "text": metin,
        "parse_mode": "Markdown",
        "reply_markup": json.dumps(inline_keyboard)
    }
    requests.post(url, data=data)


@app.route("/webhook", methods=["POST"])
def webhook():
    try:
        veri = request.get_json()
        if veri:
            telegram_gonder(veri)
            return jsonify({"status": "ok"}), 200
        return jsonify({"status": "no data"}), 400
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/", methods=["GET"])
def index():
    return "canxsupertrade webhook aktif!", 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
