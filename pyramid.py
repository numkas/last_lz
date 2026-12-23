def obem(S1,S2,h):
    if S1 < 0 or S2 < 0 or h < 0:
        return "Ошибка"
    Otvet = (1 / 3) * h * (S1 + S2 + (S1 * S2) ** 0.5)
    return f"Ответ {Otvet:.2f}"
S1 = float(input("Введите площадь нижнего основания: "))
S2 = float(input("Введите площадь верхнего основания: "))
h = float(input("Введите высоту пирамиды: "))
print(obem(S1, S2, h))
