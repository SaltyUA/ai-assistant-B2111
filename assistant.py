import random
from datetime import datetime
import os

#===========================Налаштування помічника==========================

NAME = "Джарвесенко 3000"
DEFAULT_PERSONALITY = "Високоефективний помічник Тоні Старка, тільки простіше і з українським акцентом."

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
    
mood = random.choice(["дружній", "жартівливий", "підтримуючий"])

#=============================Варіанти відповідей=============================

greatings = ["Привіт! Готовий працювати",
            "Хай. Давай завдання", 
            "Вітаю, людино!"]

jokes = ["Чому програмісти не люблять природу? Вона має занадто багато багів.",
        "Як називається котик, який пише код? Пайтончик.",
        "Чому комп'ютери ніколи не голодують? Вони завжди мають байти.",
        "Що сказав нуль одиниці? 'Ти мене доповнюєш!'",
        "Чому програмісти плутають Хелловін і Різдво? Бо 31 OCT = 25 DEC."]

motivates = ["Ти все зможеш, повір у себе!",
            "Кожен день - це новий шанс досягти мети.",
            "Не бійся помилок, вони - частина шляху до успіху."]

empty = ["Ти нічого не написав. Спробуй ще раз",
        "Порожньо як в космосі. Напиши щось",
        "Я тут, але ти мовчиш. Що сталося?",
        "Ти мене ігноруєш? Напиши щось!",
        "Варто написати щось, щоб я міг допомогти"]

personal = ["Я тут, щоб допомогти тобі з будь-якими завданнями.", 
            "Моя мета - зробити твоє життя легшим і продуктивнішим.", 
            "Я створений для того, щоб бути твоїм надійним помічником."]

fallbacks = ["Не розумію що ти хочеш. Що це має значити?", 
            "Можеш пояснити інакше?",
            "Це цікаво, але я не впевнений як відповісти.",
            "Давай спробуємо поговорити про щось інше."]

#===========================Випадкові відповіді=============================

def random_empty():
    return random.choice(empty)

def random_greating():
    return random.choice(greatings)

def random_joke():
    return random.choice(jokes)

def random_motivate():
    return random.choice(motivates)

def random_personal():
    return random.choice(personal)

def random_fallback():  
    return random.choice(fallbacks)

#============================Аналіз тексту=================================
def analyze_text(text):
    if not text:
        return "empty"
    elif "жарт" in text or "сміши" in text:
        return "joke"
    elif "мотив" in text or "порада" in text:
        return "motivate"
    elif "хто ти" in text or "що ти" in text:
        return "personal"
    elif "привіт" in text or "вітаю" in text or "хай" in text:
        return "greating"
    elif "час" in text:
        return "time"
    elif "бувай" in text or "до зустрічі" in text:
        return "exit"
    return "unknown"

#===========================Отримання відповіді=============================
def get_response(text):
    t = text.lower()
    tag = analyze_text(t)
    
    if "empty" in tag:
        return random_empty()
    if "joke" in tag:
        return random_joke()
    if "motivate" in tag:
        return random_motivate()
    if "personal" in tag:
        return random_personal()
    if "greating" in tag:
        return random_greating()
    if "time" in tag:
        return f"Зараз {datetime.now().strftime("%H:%M")}"
    if "exit" in tag:
        return "exit"
    return random_fallback()

#===============================Головна функція=============================

def main():
    print(PERSONALITY)
    print(f"{NAME}: {random_greating()}. Сьогодні я {mood}")

    while True:
        user = input("Ти: ").strip()
        response = get_response(user)
        if response == "exit":
            print(f"{NAME}: Бувай. Буду сумувати")
            break
        print(f"{NAME}: {response}")        

#==============================Запуск=======================================

if __name__ == "__main__":
    main()