import re
import json
import os

DATA_FILE = "totaal.json"

def load_total():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f).get("total", 0)
    return 0

def save_total(total):
    with open(DATA_FILE, "w") as f:
        json.dump({"total": total}, f)

total = load_total()

def process_message(message):
    global total

    message = message.strip()

    if message == "/totaal":
        return f"Totaal: {total}"

    if message == "/reset":
        total = 0
        save_total(total)
        return "Teller teruggezet naar 0."

    if re.fullmatch(r"[+-]\d+(?:[.,]\d{1,2})?", message):
        amount = float(message[1:].replace(",", "."))

        if message.startswith("+"):
            total += amount
        else:
            total -= amount

        save_total(total)
        return f"Totaal: {total:g}"

    return None

print("Signal teller gestart!")
