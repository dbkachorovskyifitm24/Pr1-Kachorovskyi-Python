def calculator():
    print("=== Калькулятор ===")
    print("Введіть вираз у форматі: число оператор число (через пробіл, напр. 5 + 3)")
    print("Введіть 'quit' для виходу, 'history' для історії")

    history = []

    while True:
        user_input = input("\n> ").strip()

        if user_input.lower() == 'quit':
            print("Робота завершена.")
            break
        elif user_input.lower() == 'history':
            if not history:
                print("Історія порожня.")
            else:
                for entry in history:
                    print(entry)
            continue

        parts = user_input.split()
        if len(parts) != 3:
            print("Некоректний формат! Використовуйте: число оператор число.")
            continue

        try:
            num1 = float(parts[0])
            op = parts[1]
            num2 = float(parts[2])
        except ValueError:
            print("Помилка: не вдалося розпізнати числа.")
            continue

        result = None
        if op == '+': result = num1 + num2
        elif op == '-': result = num1 - num2
        elif op == '*': result = num1 * num2
        elif op == '/':
            if num2 == 0:
                print("Помилка: ділення на нуль!")
                continue
            result = num1 / num2
        elif op == '//':
            if num2 == 0:
                print("Помилка: ділення на нуль!")
                continue
            result = num1 // num2
        elif op == '%':
            if num2 == 0:
                print("Помилка: ділення на нуль!")
                continue
            result = num1 % num2
        elif op == '**':
            result = num1 ** num2
        else:
            print(f"Невідомий оператор: {op}")
            continue

        expr_str = f"{num1} {op} {num2} = {result}"
        print(expr_str)
        history.append(expr_str)

if __name__ == "__main__":
    calculator()