import json
from models import Account

FILE = "data.json"


def load_accounts():
    """Читает клиентов из файла. Если файла нет, создаёт тестовых."""
    try:
        with open(FILE, encoding="utf-8") as f:
            data = json.load(f)
        return {card: Account(**d) for card, d in data.items()}
    except FileNotFoundError:
        accounts = {
            "1111": Account("1111", "1234", "Нурхан", 50000),
            "2222": Account("2222", "4321", "Айгерим", 120000),
        }
        save_accounts(accounts)
        return accounts


def save_accounts(accounts):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump({c: a.to_dict() for c, a in accounts.items()},
                  f, ensure_ascii=False, indent=2)
