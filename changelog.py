CHANGELOG_VERSION = "v1.3.1"
PREVIOUS_VERSION = "v1.3.0"

CHANGELOG = """
**Nisama v1.3.1 Changelog**

**Improved Smarter Time Awareness**
**— Nisama now remembers how long it's been!**
Nisama can recognize gaps between conversations, whether it's been hours or days, and respond accordingly.

**— Nisama's mood, energy, and recent interactions with others can now influence future conversations, making her feel more like one consistent individual.**

**— Nisama now sleeps! Messages received during this time are saved for a combined reply when she wakes up.**
Nisama sleeps from 12 AM to 6 AM GMT+8.

— Added persistent storage for messages received during sleep
— Added combined wake-up replies acknowledging missed messages
— Improved cross-conversation awareness of Nisama's mood, energy, and recent interactions
— Improved database and background task handling
— Fixed bug where `/changelog` failing when content exceeded Discord's message or embed limits
— Fixed bug where `/lore` buttons becoming unresponsive after inactivity
— Fixed bug where inaccurate time-gap awareness between conversations
— Fixed bug where clearing chat history blocking normal message handling
"""