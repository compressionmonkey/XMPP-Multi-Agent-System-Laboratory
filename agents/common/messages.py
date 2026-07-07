"""
Common message structures and constants for Python agents.
"""

class MessageTypes:
    CHAT = "chat"
    PRESENCE = "presence"
    SYSTEM = "system"
    ACTION = "action"

def create_message(sender, to, msg_type, payload):
    return {
        "from": sender,
        "to": to,
        "type": msg_type,
        "payload": payload
    }
