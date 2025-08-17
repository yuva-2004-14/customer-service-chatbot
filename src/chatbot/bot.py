from __future__ import annotations
import os
from typing import Optional
from .rules import apply_rules
from .faq_model import FAQModel

FAQ_THRESHOLD = 0.35  # adjust to be stricter/looser

class CustomerServiceBot:
    def __init__(self, data_csv: str = 'data/faqs.csv', models_dir: str = 'models'):
        self.data_csv = data_csv
        self.models_dir = models_dir
        self._load_or_train()

    def _load_or_train(self):
        try:
            self.faq = FAQModel.load(self.models_dir)
        except Exception:
            # Train on the fly for first run
            self.faq = FAQModel.train_from_csv(self.data_csv)
            self.faq.save(self.models_dir)

    def reply(self, message: str) -> str:
        # 1) Rules
        r = apply_rules(message)
        if r.matched:
            # Some rule intents have canned responses (small talk)
            if r.response:
                return r.response

            # For keyword-only intents, provide helpful guidance
            if r.intent == 'return':
                return "We accept returns within 30 days. Would you like help starting a return?"
            if r.intent == 'shipping':
                return "You can track orders from your Orders page. Share your 8–12 digit order number if you'd like me to check it."
            if r.intent == 'payment':
                return "We accept cards, UPI, net banking, and select wallets. Are you seeing a specific payment error?"
            if r.intent == 'account':
                return "For account help, you can reset your password from the sign-in page. What are you trying to do?"
            if r.intent == 'order_status':
                return r.response or "Let me check your order status."

        # 2) FAQ retrieval
        idx, score = self.faq.best_match(message)
        if score >= FAQ_THRESHOLD:
            return self.faq.answers[idx]

        # 3) Fallback
        return (            "I couldn't find an exact answer. Could you rephrase or add details? "
            "I can also connect you with a human agent if you prefer."        )
