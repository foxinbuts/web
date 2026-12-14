def prefix_to_mask(prefix: int) -> str:
    """
    Преобразует префикс сети (0..32) в маску подсети в десятичном виде.
    
    Маска — это 32-битное число, в котором первые `prefix` бит равны 1,
    а остальные (32 - prefix) бит равны 0.
    
    Пример: /24 -> 11111111.11111111.11111111.00000000 -> 255.255.255.0
    """
    if not isinstance(prefix, int) or not (0 <= prefix <= 32):
        raise ValueError("Префикс должен быть целым числом от 0 до 32")
    
    # Сдвигаем единицы влево: 32 единицы, из них оставляем только prefix старших
    mask_int = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF if prefix > 0 else 0
    
    # Разбиваем на 4 октета по 8 бит
    octets = [
        (mask_int >> 24) & 0xFF,
        (mask_int >> 16) & 0xFF,
        (mask_int >> 8)  & 0xFF,
        (mask_int)       & 0xFF,
    ]
    return ".".join(map(str, octets))


def mask_to_binary(prefix: int) -> str:
    """Возвращает двоичное представление маски (для наглядности)."""
    mask_int = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF if prefix > 0 else 0
    bits = f"{mask_int:032b}"
    return ".".join(bits[i:i+8] for i in range(0, 32, 8))


def mask_to_hex(prefix: int) -> str:
    """Шестнадцатеричное представление маски."""
    mask_int = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF if prefix > 0 else 0
    return f"0x{mask_int:08X}"


def main():
    print("Расчёт маски подсети по префиксу (0..32)")
    print("-" * 50)
    while True:
        raw = input("Введите префикс (0-32) или 'q' для выхода: ").strip()
        if raw.lower() == 'q':
            break
        try:
            prefix = int(raw)
            mask = prefix_to_mask(prefix)
            binary = mask_to_binary(prefix)
            hexval = mask_to_hex(prefix)
            hosts = max(0, 2 ** (32 - prefix) - 2) if prefix <= 30 else 2 ** (32 - prefix)
            print(f"/{prefix:<2}  маска: {mask:<16}  bin: {binary}  hex: {hexval}  "
                  f"всего адресов: {2**(32-prefix):>12,}")
            print(f"     (узлов, пригодных для хостов по классике: {hosts:,})")
        except ValueError as e:
            print(f"Ошибка: {e}")
        print("-" * 50)


if __name__ == "__main__":
    main()