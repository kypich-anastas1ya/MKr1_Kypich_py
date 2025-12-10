from utils import distance, translate

DATA_FILE = "MyData.txt"

def read_data():
    """Спроба зчитати MyData.txt та повернути дані."""
    try:
        with open(DATA_FILE, "r") as f:
            lines = f.read().strip().split("\n")

        data = {}
        for line in lines:
            key, value = line.split("=")
            data[key] = value

        lang = data.get("lang", "uk")
        Ax = float(data["Ax"])
        Ay = float(data["Ay"])
        Bx = float(data["Bx"])
        By = float(data["By"])

        return lang, Ax, Ay, Bx, By

    except:
        return None


def write_data(lang, Ax, Ay, Bx, By):
    with open(DATA_FILE, "w") as f:
        f.write(f"lang={lang}\n")
        f.write(f"Ax={Ax}\n")
        f.write(f"Ay={Ay}\n")
        f.write(f"Bx={Bx}\n")
        f.write(f"By={By}\n")


def main():
    # 1. Читаємо файл
    data = read_data()

    # Якщо файл відсутній або неправильний → просимо ввести дані
    if data is None:
        print("Введіть координати точки A (x, y):")
        Ax = float(input())
        Ay = float(input())

        print("Введіть координати точки B (x, y):")
        Bx = float(input())
        By = float(input())

        lang = input("Введіть мову інтерфейсу (uk/en): ").strip()

        if lang not in ("uk", "en"):
            lang = "uk"

        write_data(lang, Ax, Ay, Bx, By)

        print("Дані збережено у файл MyData.txt")
        return

    # Дані успішно зчитані
    lang, Ax, Ay, Bx, By = data

    if lang not in ("uk", "en"):
        lang = "uk"

    print(f"{translate('lang', lang)}: {'Українська' if lang=='uk' else 'English'}")
    print(f"{translate('coordA', lang)}  {Ax}, {Ay}")
    print(f"{translate('coordB', lang)}  {Bx}, {By}")

    # Обчислення
    distA = distance(Ax, Ay)
    distB = distance(Bx, By)

    print(f"{translate('distA', lang)} {distA:.3f}")
    print(f"{translate('distB', lang)} {distB:.3f}")

    # Хто далі від 0?
    if distA > distB:
        msg = translate("bigger", lang).format("A")
    elif distB > distA:
        msg = translate("bigger", lang).format("B")
    else:
        msg = "Відстані рівні!" if lang == "uk" else "Distances are equal!"

    print(msg)


if __name__ == "__main__":
    main()