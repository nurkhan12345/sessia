from datetime import datetime

DAILY_LIMIT = 200000  # лимит снятия в сутки, ₸


class Account:
    """Банковский счёт клиента."""

    def __init__(self, card, pin, owner, balance=0, history=None, blocked=False):
        self.card = card
        self.pin = pin
        self.owner = owner
        self.balance = balance
        self.history = history or []
        self.blocked = blocked

    def _log(self, kind, amount):
        self.history.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "type": kind,
            "amount": amount,
        })

    def withdrawn_today(self):
        """Сколько уже снято сегодня (для дневного лимита)."""
        today = datetime.now().strftime("%Y-%m-%d")
        return sum(h["amount"] for h in self.history
                   if h["type"] == "Снятие" and h["time"].startswith(today))

    def deposit(self, amount, kind="Пополнение"):
        if amount <= 0:
            raise ValueError("Сумма должна быть больше 0")
        self.balance += amount
        self._log(kind, amount)

    def withdraw(self, amount, kind="Снятие"):
        if amount <= 0:
            raise ValueError("Сумма должна быть больше 0")
        if amount > self.balance:
            raise ValueError("Недостаточно средств")
        if kind == "Снятие" and self.withdrawn_today() + amount > DAILY_LIMIT:
            left = DAILY_LIMIT - self.withdrawn_today()
            raise ValueError(f"Превышен дневной лимит. Можно снять ещё: {left} ₸")
        self.balance -= amount
        self._log(kind, amount)

    def change_pin(self, old_pin, new_pin):
        if old_pin != self.pin:
            raise ValueError("Старый PIN неверный")
        if not (new_pin.isdigit() and len(new_pin) == 4):
            raise ValueError("PIN должен состоять из 4 цифр")
        self.pin = new_pin

    def to_dict(self):
        return self.__dict__
