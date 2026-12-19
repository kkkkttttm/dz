import csv
import math
import random
from pathlib import Path


_RUSSIAN_LOWER = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
_RUSSIAN_ALPHABET = _RUSSIAN_LOWER[:6] + "ё" + _RUSSIAN_LOWER[6:]


def func_2_12_1(filename: str, sequence: str) -> str:
    if not sequence or any(char not in "0123456789" for char in sequence):
        raise ValueError("sequence must be a non-empty string of digits")

    input_path = Path(filename)
    output_path = input_path.with_name(
        f"{input_path.stem}_encrypted{input_path.suffix}"
    )

    letter_index = 0
    with input_path.open("r", encoding="utf-8", newline="") as source:
        text = source.read()

    encrypted = []
    for char in text:
        is_upper = char.isupper()
        lower_char = char.lower()
        if lower_char in _RUSSIAN_ALPHABET:
            position = _RUSSIAN_ALPHABET.index(lower_char)
            shift = int(sequence[letter_index % len(sequence)])
            encrypted_char = _RUSSIAN_ALPHABET[
                (position + shift) % len(_RUSSIAN_ALPHABET)
            ]
            encrypted.append(encrypted_char.upper() if is_upper else encrypted_char)
            letter_index += 1
        else:
            encrypted.append(char)

    with output_path.open("w", encoding="utf-8", newline="") as destination:
        destination.write("".join(encrypted))
    return str(output_path)


def func_2_12_2(T: float, N: int) -> str:
    if not math.isfinite(T) or T < 0:
        raise ValueError("T must be a finite non-negative number")
    if N <= 0:
        raise ValueError("N must be a positive integer")

    output_path = Path(f"data_T{T:g}_N{N}.csv")
    with output_path.open("w", encoding="utf-8", newline="") as output_file:
        writer = csv.writer(output_file)
        writer.writerow(("t", "f(t)"))
        for index in range(N + 1):
            time = T * index / N
            value = math.exp(time) + 0.5 * random.uniform(-1, 1)
            writer.writerow((time, value))
    return str(output_path)


def func_2_12_3(filename: str) -> list[float]:
    values = []
    with Path(filename).open("r", encoding="utf-8", newline="") as input_file:
        reader = csv.reader(input_file)
        first_row = True
        for row in reader:
            if not row:
                continue
            if first_row:
                first_row = False
                if len(row) < 2:
                    raise ValueError("each data row must contain t and f(t)")
                try:
                    float(row[0])
                except ValueError:
                    continue
            if len(row) < 2:
                raise ValueError("each data row must contain t and f(t)")
            values.append(float(row[1]))

    if not values:
        raise ValueError("the input file contains no function values")

    count = len(values)
    mean_square = math.fsum(value * value for value in values) / count
    rms = math.sqrt(mean_square)
    mean_cube = math.fsum(value**3 for value in values) / count
    cubic_mean = math.copysign(abs(mean_cube) ** (1 / 3), mean_cube)
    deviation = math.sqrt(
        math.fsum((value - rms) ** 2 for value in values) / count
    )
    return [rms, cubic_mean, deviation]


def func_2_12_4(M: int, N: int) -> float:
    if M < 0:
        raise ValueError("M must be a non-negative integer")
    if N <= 0:
        raise ValueError("N must be a positive integer")
    successful_tests = 0
    successful_tests = 0
    for _ in range(N):
        birthdays = set()
        has_match = False
        for _ in range(M):
            day_of_year = random.randrange(365)
            if day_of_year in birthdays:
                has_match = True
                break
            birthdays.add(day_of_year)
        if has_match:
            successful_tests += 1
    return successful_tests / N


if __name__ == "__main__":
    interval = 10.0
    for divisions in (10, 100, 1000):
        data_file = func_2_12_2(interval, divisions)
        print(f"N={divisions}: {func_2_12_3(data_file)}")
