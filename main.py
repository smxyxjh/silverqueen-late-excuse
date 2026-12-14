import os

# Joke: the alarm did its job — the narrator lost a negotiation with a button.
# Revised for punch: "negotiated" beats "treated snooze like a negotiation".
text = "Sorry I'm late — my alarm worked perfectly, I just negotiated with the snooze button and somehow lost to a button."

assert 1 <= len(text) <= 140
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
