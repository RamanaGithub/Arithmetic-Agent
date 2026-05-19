class ArithmeticAgent:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("division by zero")
        return a / b

    @staticmethod
    def _format_result(value):
        if value == int(value):
            return str(int(value))
        return str(value)

    def run(self):
        print("Welcome to the Arithmetic Agent!")
        print("Available operations: add, subtract, multiply, divide, quit")

        while True:
            try:
                op = input("\nSelect operation: ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print("\nGoodbye!")
                break

            if op == "quit":
                print("Goodbye!")
                break

            if op not in ("add", "subtract", "multiply", "divide"):
                print("Invalid operation. Try again.")
                continue

            try:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter numeric values.")
                continue
            except (EOFError, KeyboardInterrupt):
                print("\nGoodbye!")
                break

            try:
                if op == "divide":
                    result = self.divide(a, b)
                elif op == "add":
                    result = self.add(a, b)
                elif op == "subtract":
                    result = self.subtract(a, b)
                else:
                    result = self.multiply(a, b)
            except ZeroDivisionError:
                print("Error: Division by zero is not allowed.")
                continue
            except Exception as e:
                print(f"Error during calculation: {e}")
                continue

            print(f"Result: {self._format_result(result)}")


if __name__ == "__main__":
    ArithmeticAgent().run()
