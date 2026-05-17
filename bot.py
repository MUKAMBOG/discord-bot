import discord
import asyncio
import threading
from flask import Flask, request, jsonify

# ==========================================
#        APNI VALUES YAHAN DAALO
BOT_TOKEN     = "MTUwNTU5MzIyNzE4NzcxNjExNg.GqKtQy.yqrbYQxnhDzmvU4sZy7NAHMVulV-ezoT2q0h8A"
GUILD_ID      = 1482273464948887644
VC_CHANNEL_ID = 1482273465418518530
SECRET_KEY    = "MUKAM-SECRET-2026"
# ==========================================

app_flask = Flask(__name__)
bot = discord.Client(intents=discord.Intents.all())

@app_flask.route('/check', methods=['GET'])
def check_user():
    user_id = request.args.get('user_id')
    if not user_id:
        return jsonify({"status": "error", "message": "No user_id provided"}), 400

    guild = bot.get_guild(GUILD_ID)
    if guild is None:
        return jsonify({"status": "error", "message": "Guild not found"}), 500

    try:
        member = guild.get_member(int(user_id))
    except:
        return jsonify({"status": "error", "message": "Invalid user_id"}), 400

    if member is None:
        return jsonify({"status": "fail", "message": "User not in server"}), 200

    # Check Voice Channel
    if member.voice is None:
        return jsonify({"status": "fail", "message": "Pehle VC mein aao!"}), 200

    if member.voice.channel.id != VC_CHANNEL_ID:
        return jsonify({"status": "fail", "message": "Galat VC mein ho!"}), 200

    # Check Screen Share
    if not member.voice.self_stream:
        return jsonify({"status": "fail", "message": "Screen Share ON karo!"}), 200

    # Dono conditions pass
    return jsonify({"status": "ok", "token": SECRET_KEY}), 200

@bot.event
async def on_ready():
    print(f"✅ Bot Online: {bot.user}")
    print(f"✅ Server mein check ke liye ready!")

def run_flask():
    app_flask.run(host="0.0.0.0", port=5000)

if __name__ == "__main__":
    threading.Thread(target=run_flask, daemon=True).start()
    bot.run(BOT_TOKEN)
