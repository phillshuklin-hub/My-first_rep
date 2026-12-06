import re

# Регулярное выражение для HEX-цвета: #RRGGBB или #RGB
HEX_COLOR_PATTERN = re.compile(r'#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b')


def find_hex_colors(text):
    """Находит все корректные HEX-цвета в тексте."""
    return HEX_COLOR_PATTERN.findall(text)


def is_hex_color(value):
    """Проверяет, является ли строка корректным HEX-цветом целиком."""
    return HEX_COLOR_PATTERN.fullmatch(value) is not None


def find_in_file(path):
    """Ищет HEX-цвета в файле."""
    with open(path, 'r', encoding='utf-8') as f:
        return find_hex_colors(f.read())


def find_on_page(url):
    """Ищет HEX-цвета на веб-странице по URL."""
    import requests
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return find_hex_colors(response.text)


def main():
    print("1 - проверить строку")
    print("2 - найти в файле")
    print("3 - найти на веб-странице")
    choice = input("Выберите режим: ").strip()

    match choice:
        case '1':
            value = input("Введите HEX-цвет: ").strip()
            if is_hex_color(value):
                print(f"'{value}' - корректный HEX-цвет")
            else:
                print(f"'{value}' - НЕкорректный HEX-цвет")
        case '2':
            path = input("Путь к файлу: ").strip()
            colors = find_in_file(path)
            print(f"Найдено цветов: {len(colors)}")
            for c in colors:
                print(c)
        case '3':
            url = input("URL: ").strip()
            colors = find_on_page(url)
            print(f"Найдено цветов: {len(colors)}")
            for c in colors:
                print(c)
        case _:
            print("Неизвестный режим")


if __name__ == '__main__':
    main()
