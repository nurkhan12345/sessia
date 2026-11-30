import random
from models import Account


def login(accounts):
    """Вход по карте и PIN. Три ошибки подряд блокируют карту."""
    card = input("Номер карты: ").strip()
    acc = accounts.get(card)
    if not acc:
        print("Карта не найдена")
        return None
    if acc.blocked:
        print("Карта заблокирована. Обратитесь в банк.")
        return None
    for attempt in range(3):
        if input("PIN: ").strip() == acc.pin:
            print(f"\nЗдравствуйте, {acc.owner}!")
            return acc
        print(f"Неверный PIN. Осталось попыток: {2 - attempt}")
    acc.blocked = True
    print("Карта заблокирована")
    return None


def transfer(accounts, acc, target_card, amount):
    """Перевод: списываем у отправителя, зачисляем получателю."""
    target = accounts.get(target_card)
    if not target:
        raise ValueError("Получатель не найден")
    if target is acc:
        raise ValueError("Нельзя переводить самому себе")
    if target.blocked:
        raise ValueError("Карта получателя заблокирована")
    acc.withdraw(amount, kind="Перевод (исходящий)")
    target.deposit(amount, kind="Перевод (входящий)")


def register(accounts):
    """Создание новой карты."""
    owner = input("Ваше имя: ").strip()
    if not owner:
        raise ValueError("Имя не может быть пустым")
    pin = input("Придумайте PIN (4 цифры): ").strip()
    if not (pin.isdigit() and len(pin) == 4):
        raise ValueError("PIN должен состоять из 4 цифр")
    card = str(random.randint(1000, 9999))
    while card in accounts:
        card = str(random.randint(1000, 9999))
    accounts[card] = Account(card, pin, owner)
    print(f"Карта создана. Ваш номер: {card}")


def read_amount():
    """Безопасно читает сумму: не падает, если ввели буквы."""
    try:
        return float(input("Сумма: ").replace(",", "."))
    except ValueError:
        raise ValueError("Введите число")
