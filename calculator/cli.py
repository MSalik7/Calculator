from .evaluator import Evaluator

def start_cli():
    evaluator = Evaluator()
    print("Python CLI Calculator. Enter 'quit' to exit.")
    while True:
        expression = input(">>> ")
        if expression.lower() == 'quit':
            break
        if not expression.strip():
            continue
        
        result = evaluator.evaluate(expression)
        print(f"Result: {result}")