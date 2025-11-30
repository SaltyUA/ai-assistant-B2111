import random
from datetime import datetime
import os

NAME = "Jarvis"
DEFAULT_PERSONALITY = "Дружній сусідський помічний"

def load_persona(filename="persona.txt"):
    if os.path.exists(filename):
        try:
            with open(filename, "r", encoding="utf-8") as f:
                text = f.read().strip()
                if text:
                    return text
        except Exception:
            pass
    return DEFAULT_PERSONALITY    
                
PERSONALITY = load_persona()
    
greatings = ["Привіт! Готовий працювати", "Хай. Давай завдання", "Вітаю, людино"]

jokes = ["Жарт 1", "Жарт 2", "Жарт 3"]

motivates = []

empty = []

personal = []

fallbacks = []

def random_greating():
    return random.choice(greatings)

def random_joke():
    return random.choice(jokes)

def analyze_text(text):
    if not text:
        return "empty"
    elif "жарт" in text or "сміши" in text:
        return "joke"
    elif "мотив" in text or "порада" in text:
        return "motivate"
    elif "час" in text:
        return "time"
    elif "бувай" in text or "до зустрічі" in text:
        return "exit"
    return "unknown"

def get_response(text):
    t = text.lower()
    tag = analyze_text(t)
    
    if "empty" in tag:
        return f"{NAME}: Ти нічого не написав. Спробуй ще раз"
    if "joke" in tag:
        return f"{NAME}: {random_joke()}"
    if "time" in tag:
        return f"{NAME}: Зараз {datetime.now().strftime("%H:%M")}"
    if "exit" in tag:
        return "exit"
    return f"{NAME}: Не розумію що ти хочеш. Що це має значити? - '{text}'"

def main():
    print(PERSONALITY)
    print(f"{NAME}: {random_greating()}")
    while True:
        user = input("Ти: ").strip()
        response = get_response(user)
        if response == "exit":
            print(f"{NAME}: Бувай. Буду сумувати")
            break
        print(response)        

if __name__ == "__main__":
    main()