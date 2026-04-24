from typing import Iterable, Tuple


def calculate_list_statistics(numbers: Iterable[float]) -> Tuple[float, float, float, float]:
    """
    Calculate total, mean, maximum, and minimum values for a sequence of numbers.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        A tuple containing (total, mean, maximum, minimum).

    Raises:
        ValueError: If the input sequence is empty.
    """
    values = list(numbers)
    if not values:
        raise ValueError("numbers must contain at least one value")

    total = sum(values)
    mean = total / len(values)
    maximum = max(values)
    minimum = min(values)
    return total, mean, maximum, minimum


def format_statistics(total: float, mean: float, maximum: float, minimum: float) -> str:
    return (
        f"total: {total}\n"
        f"media: {mean}\n"
        f"maior: {maximum}\n"
        f"menor: {minimum}"
    )


if __name__ == "__main__":
    numbers = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]
    total, mean, max_value, min_value = calculate_list_statistics(numbers)
    print(format_statistics(total, mean, max_value, min_value))