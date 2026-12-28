while True:
    print("\nBasic Calculator (+, -, *, /) or 'q' to quit")
    op = input("Operation: ").strip()
    if op.lower() == "q":
        break

    if op not in {"+", "-", "*", "/"}:
        print("Invalid operation. Choose +, -, *, /, or q.")
        continue

    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
    except ValueError:
        print("Please enter valid numbers.")
        continue

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            print("Cannot divide by zero.")
            continue
        result = a / b

    print(f"Result: {result:g}")