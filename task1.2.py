def main():
    raw_input = input("Введіть число: ")

    try:
        num_int = int(raw_input)
        num_float = float(raw_input)
        num_bool = bool(num_int)

        print(f"int: {num_int}, type: {type(num_int)}")
        print(f"float: {num_float}, type: {type(num_float)}")
        print(f"bool: {num_bool}, type: {type(num_bool)}")
        print(f"Чи є цілим числом (isinstance): {isinstance(num_int, int)}")
    except ValueError:
        print("Помилка: введене значення не є цілим числом!")

    name = input("Введіть ваше ім'я: ")
    age = input("Введіть ваш вік (цифрами): ")
    print(f"Користувач: {name:>10} | Вік: {age:0>3} років")

    my_range = list(range(5))
    print(f"Список з range(): {my_range}")
    print(f"Довжина списку len(): {len(my_range)}")
    print(f"ID об'єкта списку id(): {id(my_range)}")

if __name__ == "__main__":
    main()