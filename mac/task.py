import os
import sys

MANUF_FILE = "manuf.txt"


def load_prefixes(path):
    """Читает файл префиксов и возвращает словарь {ПРЕФИКС: производитель}.
    Ключ — 6 hex-символов без разделителей, верхний регистр (например 'F07959')."""
    prefixes = {}
    if not os.path.exists(path):
        print(f"Ошибка: файл '{path}' не найден.")
        sys.exit(1)

    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t", 1)
            if len(parts) != 2:
                continue
            prefix, vendor = parts
            # убираем разделители : - . и приводим к верхнему регистру
            prefix = prefix.strip().upper()
            for sep in (":", "-", "."):
                prefix = prefix.replace(sep, "")
            if len(prefix) != 6:
                continue
            prefixes[prefix] = vendor.strip()
    return prefixes


def normalize_mac(mac):
    """Приводит MAC к 12 hex-символам без разделителей, верхний регистр.
    Возвращает None, если MAC некорректен."""
    mac = mac.strip().upper()
    for sep in (":", "-", ".", " "):
        mac = mac.replace(sep, "")
    if len(mac) != 12:
        return None
    try:
        int(mac, 16)
    except ValueError:
        return None
    return mac


def main():
    prefixes = load_prefixes(MANUF_FILE)
    print(f"Загружено префиксов: {len(prefixes)}")

    while True:
        mac = input("\nВведите MAC-адрес (например F0-79-59-70-A7-20) или пустую строку для выхода: ")
        if not mac.strip():
            break

        norm = normalize_mac(mac)
        if norm is None:
            print("Некорректный MAC-адрес. Ожидается 6 байт, например F0-79-59-70-A7-20.")
            continue

        prefix = norm[:6]
        vendor = prefixes.get(prefix)
        if vendor:
            print(f"Префикс {prefix} → производитель: {vendor}")
        else:
            print(f"Префикс {prefix} не найден в базе (производитель неизвестен).")


if __name__ == "__main__":
    main()