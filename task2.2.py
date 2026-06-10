import math

def triangle_type(a: float, b: float, c: float) -> str:
    if a + b <= c or a + c <= b or b + c <= a:
        return "не є трикутником"

    if a == b == c:
        return "рівносторонній"

    is_right = False
    sides = sorted([a, b, c])
    if abs(sides[0]**2 + sides[1]**2 - sides[2]**2) < 1e-9:
        is_right = True

    if a == b or b == c or a == c:
        if is_right:
            return "рівнобедрений прямокутний"
        return "рівнобедрений"

    if is_right:
        return "прямокутний"

    return "різносторонній"

def triangle_area(a: float, b: float, c: float) -> float:
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))

def main():
    try:
        a = float(input("Введіть сторону a: "))
        b = float(input("Введіть сторону b: "))
        c = float(input("Введіть сторону c: "))

        t_type = triangle_type(a, b, c)
        print(f"Тип трикутника: {t_type}")

        if t_type != "не є трикутником":
            area = triangle_area(a, b, c)
            print(f"Площа трикутника: {area:.2f}")
    except ValueError:
        print("Помилка: введіть коректні числа.")

if __name__ == "__main__":
    main()