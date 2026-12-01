def reverse_string(text: str) -> str:
    """Return the given string in reverse order."""
    return text[::-1]


def test_string_methods(sample: str) -> dict[str, str]:
    """Demonstrate standard string formatting and trimming methods."""
    return {
        "original": repr(sample),
        "strip": repr(sample.strip()),
        "capitalize": repr(sample.capitalize()),
        "title": repr(sample.title()),
        "upper": repr(sample.upper()),
        "lower": repr(sample.lower()),
    }


def discriminant(a: float, b: float, c: float) -> float:
    """Calculate the discriminant"""
    return b**2 - 4 * a * c


if __name__ == "__main__":
    word = input("Введіть рядок для обернення: ")
    print("Обернений рядок:", reverse_string(word))

    raw_text = "  привіт з чернігова, світ python!  "
    print("\nТестування методів рядка:")
    for method_name, output in test_string_methods(raw_text).items():
        print(f"  {method_name}: {output}")

    a = float(input("\nВведіть коефіцієнт a: "))
    b = float(input("Введіть коефіцієнт b: "))
    c = float(input("Введіть коефіцієнт c: "))
    print(f"Дискримінант D = {discriminant(a, b, c)}")