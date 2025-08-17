from src.chatbot import CustomerServiceBot

def test_greeting():
    bot = CustomerServiceBot()
    r = bot.reply('hello')
    assert 'Hi' in r

def test_faq_match():
    bot = CustomerServiceBot()
    r = bot.reply('How do I return a product?')
    assert 'returns' in r.lower() or 'return' in r.lower()

def test_fallback():
    bot = CustomerServiceBot()
    r = bot.reply('blabla mystery query 123')
    assert 'I couldn\'t find' in r
