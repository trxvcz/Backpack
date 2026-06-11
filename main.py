import time
from os import name


def time_decorator(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} zajelo {(end - start):.6f} sekund")
        return result
    return wrapper

@time_decorator
def brute_force(items, backpack_max_weight):
    best_backpack = []
    max_value = 0
    best_weight = 0

    def find_combinations(index, current_pack, current_weight, current_value):
        nonlocal max_value, best_backpack, best_weight

        if current_weight > backpack_max_weight:
            return
        if index == len(items):
            if current_value > max_value:
                max_value = current_value
                best_backpack = list(current_pack)
                best_weight = current_weight
            return

        current_pack.append(items[index])
        find_combinations(index + 1, current_pack, current_weight + items[index][0], current_value + items[index][1])
        current_pack.pop()

        find_combinations(index + 1, current_pack, current_weight, current_value)

    find_combinations(0, [], 0, 0)

    return best_backpack, max_value, best_weight

@time_decorator
def discrete(items, backpack_max_weight):
    backpack = []
    current_weight = 0
    current_value = 0

    sorted_items = sorted(items, key=lambda x: x[1] / x[0], reverse=True)

    for item in sorted_items:
        if current_weight + item[0] <= backpack_max_weight:
            backpack.append(item)
            current_weight += item[0]
            current_value += item[1]

    return backpack, current_value, current_weight


def main():
    backpack_size = int(input("Enter backpack size: "))

    items = []
    print("Podaj przedmioty (naciśnij Enter w pustej linii, aby zakończyć): ")
    while True:
        line = input()
        if not line.strip():
            break

        parts = line.split(";")
        if len(parts) == 3:
            name = parts[0].strip()
            weight = float(parts[1])
            value = float(parts[2])

            items.append([weight,value,name])
    print("wszystkie itemki")
    print(items,'\n')
    print()

    print("\nWynik algorytmu zachłannego (Discrete):")
    disc_pack, disc_val, disc_weight = discrete(items, backpack_size)
    print(f"Zawartość: {disc_pack}")
    print(f"Wartość: {disc_val}, Waga: {disc_weight}")

    print("\nWynik algorytmu siłowego (Brute Force):")
    brute_pack, brute_val, brute_weight = brute_force(items, backpack_size)
    print(f"Zawartość: {brute_pack}")
    print(f"Wartość: {brute_val}, Waga: {brute_weight}")












if __name__ == "__main__":
    main()