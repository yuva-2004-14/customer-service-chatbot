import re
from dataclasses import dataclass
from typing import Optional, Tuple

@dataclass
class RuleResult:
    matched: bool
    response: Optional[str] = None
    intent: Optional[str] = None
    meta: Optional[dict] = None

_GREET = re.compile(r"\b(hi|hello|hey|good\s*(morning|afternoon|evening))\b", re.I)
_THANKS = re.compile(r"\b(thanks|thank you|thx|tysm)\b", re.I)
_BYE = re.compile(r"\b(bye|goodbye|see you|ttyl)\b", re.I)
_AGENT = re.compile(r"\b(agent|human|representative|person)\b", re.I)
_COMPLAINT = re.compile(r"\b(not\s*working|broken|issue|problem|terrible|worst|angry|frustrated|hate)\b", re.I)
_ORDER_NUM = re.compile(r"\b(\d{8,12})\b")

# Keyword buckets for quick intents
_KEYWORDS = {
    'return': re.compile(r"\breturn(s)?|refund(s)?|exchange(s)?\b", re.I),
    'shipping': re.compile(r"\b(ship|shipping|delivery|track|tracking)\b", re.I),
    'payment': re.compile(r"\b(payment|pay|card|upi|wallet)\b", re.I),
    'account': re.compile(r"\b(account|login|password|sign in|sign-in|reset)\b", re.I),
}

def apply_rules(message: str) -> RuleResult:
    text = message.strip()

    if _GREET.search(text):
        return RuleResult(True, "Hi! I'm your virtual assistant. How can I help today?", intent="greeting")
    if _THANKS.search(text):
        return RuleResult(True, "You're welcome! If there's anything else, just ask.", intent="thanks")
    if _BYE.search(text):
        return RuleResult(True, "Goodbye! Have a great day.", intent="goodbye")
    if _AGENT.search(text):
        return RuleResult(True, "I can connect you with a human agent. Please share a brief summary of the issue first.", intent="escalate")
    if _COMPLAINT.search(text):
        return RuleResult(True, "I'm really sorry you're having trouble. I can help fix this or connect you to a specialist. Could you share a few details?", intent="complaint")

    # Quick keyword-to-hint intents
    for intent, rx in _KEYWORDS.items():
        if rx.search(text):
            return RuleResult(True, response=None, intent=intent)  # Let higher layer pick a reply

    # Order number detection
    m = _ORDER_NUM.search(text)
    if m:
        return RuleResult(True, response=f"Thanks! I found order number {m.group(1)}. Let me check… For privacy, I'll share general status here and email full details.", intent="order_status", meta={"order_number": m.group(1)})

    return RuleResult(False)
