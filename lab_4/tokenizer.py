OPERATORS = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
}


def tokenize(expression: str) -> list:
    """Convert a raw math expression string into a flat list of typed tokens."""
    # Holds parsed numbers (int/float), parentheses ('(', ')'), and operators.
    tokens = []
    i = 0
    length = len(expression)

    while i < length:
        ch = expression[i]

        # Skip spaces, tabs, or newlines so spacing does not affect parsing.
        if ch.isspace():
            i += 1
            continue

        # Parse a full numeric literal (integer or decimal), starting at a digit or dot.
        if ch.isdigit() or ch == ".":
            j = i
            dot_count = 0

            # Advance j while characters belong to the same number token.
            while j < length and (expression[j].isdigit() or expression[j] == "."):
                if expression[j] == ".":
                    dot_count += 1
                j += 1

            # A valid floating-point literal can contain at most one decimal point.
            if dot_count > 1:
                raise ValueError("Некоректний формат числа з кількома крапками.")

            num_str = expression[i:j]
            # Convert to float if a decimal point is present, otherwise keep as int.
            tokens.append(float(num_str) if "." in num_str else int(num_str))

            # Jump index past the entire parsed number instead of incrementing by 1.
            i = j
            continue

        # Parentheses group sub-expressions and are emitted as standalone tokens.
        if ch in ("(", ")"):
            tokens.append(ch)
            i += 1
            continue

        # Handle arithmetic operators (+, -, *, /).
        if ch in OPERATORS:
            # A '-' is unary when it starts the expression or follows '(' or another operator,
            # e.g. "-5", "(-3+2)", or "4*-2".
            is_unary_minus = ch == "-" and (
                len(tokens) == 0 or tokens[-1] in ("(", "+", "-", "*", "/")
            )

            # Prepending 0 turns unary "-x" into binary "0 - x" for standard RPN evaluation.
            if is_unary_minus:
                tokens.append(0)

            tokens.append(ch)
            i += 1
            continue

        # Any unexpected character (letters, unknown symbols) is rejected early.
        raise ValueError(f"Недопустимий символ: '{ch}'")

    return tokens