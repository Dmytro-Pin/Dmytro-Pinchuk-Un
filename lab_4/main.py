from rpn_engine import evaluate_rpn, infix_to_rpn


def run_cli() -> None:
    print("Консольний калькулятор на базі ЗПН")
    print("Операції: +, -, *, /, дужки (), унарний мінус")
    print("Для виходу введіть 'вихід' або 'exit'\n")

    while True:
        # Read a line from the console and trim surrounding whitespace.
        user_input = input("Введіть вираз: ").strip()

        # Allow exiting the loop in either Ukrainian or English.
        if user_input.lower() in ("вихід", "exit"):
            print("Роботу завершено.")
            break

        # Skip empty lines without printing an error message.
        if not user_input:
            continue

        try:
            # Stage 1: build the Reverse Polish Notation token list from the infix expression.
            rpn_sequence = infix_to_rpn(user_input)
            # Format tokens as a space-separated string to display the intermediate RPN form.
            rpn_str = " ".join(str(item) for item in rpn_sequence)

            # Stage 2: compute the final numerical value directly from the RPN sequence.
            result = evaluate_rpn(rpn_sequence)

            print(f"ЗПН: {rpn_str}")
            print(f"Результат: {result}\n")
        except (ValueError, ZeroDivisionError) as exc:
            # Report invalid syntax, bad characters, or division by zero cleanly without crashing.
            print(f"Помилка: {exc}\n")


# Start the console application directly when running this file.
run_cli()