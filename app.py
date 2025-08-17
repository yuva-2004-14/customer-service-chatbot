from __future__ import annotations
from flask import Flask, render_template, request, jsonify
from src.chatbot import CustomerServiceBot

app = Flask(__name__)
bot = CustomerServiceBot()

@app.route('/')
def index():
    return render_template('index.html')

@app.post('/chat')
def chat():
    data = request.get_json(force=True)
    user_msg = (data or {}).get('message', '').strip()
    if not user_msg:
        return jsonify({'ok': False, 'response': "Please type a message."}), 400
    reply = bot.reply(user_msg)
    return jsonify({'ok': True, 'response': reply})

if __name__ == '__main__':
    app.run(debug=True)
