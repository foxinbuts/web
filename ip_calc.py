import sys
import ipaddress
from pathlib import Path


def main(path: str) -> None:
    lines = Path(path).read_text(encoding="utf-8").splitlines()

    nets = []
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        try:
            net = ipaddress.ip_network(line, strict=False)
            nets.append(net)
        except ValueError as e:
            print(f"[!] Пропущено: {line!r} ({e})", file=sys.stderr)

    # Сумма по всем записям (с возможными пересечениями)
    total_raw = sum(n.num_addresses for n in nets)

    # Объединённые (уникальные) диапазоны
    merged = list(ipaddress.collapse_addresses(nets))
    total_unique = sum(n.num_addresses for n in merged)

    print(f"Всего записей:            {len(nets)}")
    print(f"Сумма по всем записям:    {total_raw:,} адресов")
    print(f"Уникальных адресов:       {total_unique:,}")
    print(f"После объединения:        {len(merged)} подсетей")
    print(f"Эквивалент /24:           {total_unique / 256:,.2f}")
    print(f"Доля от IPv4:             {total_unique / 2**32 * 100:.4f} %")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "blocked_networks.txt")