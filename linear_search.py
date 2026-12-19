"""Линейный поиск: реализация, демо и замер времени.

Задания:
1. Реализация linear_search(items, target) -> индекс или -1.
2. Анализ сложности см. в README.
3. Демо на списке из 100 случайных чисел.
4. Сравнение времени для списков 10 / 100 / 1000 элементов + график.
"""

import random
import time
import statistics


def linear_search(items, target):
    """Возвращает индекс первого вхождения target в items или -1, если не найден."""
    for i, value in enumerate(items):
        if value == target:
            return i
    return -1


def make_random_list(n, seed=42):
    """Список из n случайных чисел 0..999 (с фиксированным зерном)."""
    rng = random.Random(seed)
    return [rng.randint(0, 999) for _ in range(n)]


def demo_random_list():
    """Задание 3: список из 100 случайных чисел и несколько поисков."""
    numbers = make_random_list(100)
    print("Список из 100 случайных чисел:")
    print(numbers)
    print()
    for target in [numbers[0], numbers[49], numbers[-1], 12345, numbers[10]]:
        idx = linear_search(numbers, target)
        status = f"найден на позиции {idx}" if idx != -1 else "НЕ найден (-1)"
        print(f"Поиск {target}: {status}")
    return numbers


def benchmark(sizes=(10, 100, 1000), repeats=200):
    """Задание 4: среднее время поиска для разных размеров списков.

    В каждом повторе создаётся новый случайный список и ищется
    случайный элемент из него — так усредняются лучший и худший случаи.
    """
    results = []
    for size in sizes:
        times = []
        for _ in range(repeats):
            data = [random.randint(0, 10**9) for _ in range(size)]
            target = random.choice(data)
            start = time.perf_counter()
            linear_search(data, target)
            end = time.perf_counter()
            times.append(end - start)
        results.append((size, statistics.mean(times), statistics.median(times)))
    return results


if __name__ == "__main__":
    demo_random_list()
    print()
    for size, mean, med in benchmark():
        print(f"размер {size:>5}: среднее {mean*1000:8.4f} мс, медиана {med*1000:8.4f} мс")
