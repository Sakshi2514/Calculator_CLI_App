def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): return "Error! Division by zero." if b == 0 else a / b

def main():
    print("=== Simple CLI Calculator ===")
    while True:
        op = input("Enter operation (+, -, *, /) or 'exit': ").strip()
        if op.lower() == 'exit':
            print("Goodbye!"); break
        if op not in ['+', '-', '*', '/']:
            print("Invalid operation."); continue
        try:
            a = float(input("First number: "))
            b = float(input("Second number: "))
        except ValueError:
            print("Please enter valid numbers."); continue
        if op == '+': print("Result:", add(a, b))
        elif op == '-': print("Result:", subtract(a, b))
        elif op == '*': print("Result:", multiply(a, b))
        elif op == '/': print("Result:", divide(a, b))
        print("-" * 30)

if __name__ == "__main__":
    main()
