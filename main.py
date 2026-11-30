from storage import load_accounts, save_accounts
from atm import login, transfer, register, read_amount


def session(accounts, acc):
    """Меню авторизованного клиента."""
    while True:
        print("\n--- МЕНЮ ---")
        print("1. Баланс\n2. Пополнить\n3. Снять\n4. Перевод")
        print("5. История\n6. Сменить PIN\n0. Выход")
        choice = input("> ").strip()
        try:
            if choice == "1":
                print(f"Баланс: {acc.balance:.2f} ₸")
            elif choice == "2":
                acc.deposit(read_amount())
                print("Готово")
            elif choice == "3":
                acc.withdraw(read_amount())
                print("Заберите деньги")
            elif choice == "4":
                target = input("Карта получателя: ").strip()
                transfer(accounts, acc, target, read_amount())
                print("Перевод выполнен")
            elif choice == "5":
                if not acc.history:
                    print("Операций пока нет")
                for h in acc.history[-10:]:
                    print(f"{h['time']}  {h['type']:<22} {h['amount']} ₸")
            elif choice == "6":
                acc.change_pin(input("Старый PIN: "), input("Новый PIN: "))
                print("PIN изменён")
            elif choice == "0":
                print("До свидания!")
                break
            else:
                print("Нет такого пункта")
        except ValueError as e:
            print("Ошибка:", e)
        save_accounts(accounts)  # сохраняем после каждой операции


def main():
    accounts = load_accounts()
    while True:
        print("\n=== БАНКОМАТ ===")
        print("1. Войти\n2. Создать карту\n0. Выключить")
        choice = input("> ").strip()
        if choice == "1":
            acc = login(accounts)
            save_accounts(accounts)  # на случай блокировки карты
            if acc:
                session(accounts, acc)
        elif choice == "2":
            try:
                register(accounts)
                save_accounts(accounts)
            except ValueError as e:
                print("Ошибка:", e)
        elif choice == "0":
            break


if __name__ == "__main__":
    main()
