import sys

def analyze_log(path):
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                for level in counts:
                    if f" {level} " in line:
                        counts[level] += 1
                        break
    except FileNotFoundError:
        print(f"Ошибка: файл '{path}' не найден.")
        return

    print("Сводка по журналу:")
    for level, count in counts.items():
        print(f"  {level}: {count}")
    print(f"  Всего строк: {sum(counts.values())}")


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "practice5/app.log"
    analyze_log(path)