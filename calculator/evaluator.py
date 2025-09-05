import math

class Evaluator:
    """
    Evaluates a mathematical expression using the Shunting-yard algorithm
    and Reverse Polish Notation (RPN).
    """

    def __init__(self, expression):
        self.expression = expression
        self.output_queue = []
        self.operator_stack = []
        # Precedence for operators, higher value means higher precedence
        self.precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
        # Functions that take a single argument
        self.functions = {'sin', 'cos', 'tan', 'log', 'sqrt'}

    def _shunting_yard(self, tokens):
        """
        Converts an infix expression to a postfix expression (RPN).
        """
        for token in tokens:
            if self._is_number(token):
                self.output_queue.append(token)
            elif token in self.functions:
                self.operator_stack.append(token)
            elif token in self.precedence:
                while (self.operator_stack and self.operator_stack[-1] != '(' and
                       (self.precedence.get(self.operator_stack[-1], 0) >= self.precedence.get(token, 0))):
                    self.output_queue.append(self.operator_stack.pop())
                self.operator_stack.append(token)
            elif token == '(':
                self.operator_stack.append(token)
            elif token == ')':
                while self.operator_stack and self.operator_stack[-1] != '(':
                    self.output_queue.append(self.operator_stack.pop())
                if self.operator_stack and self.operator_stack[-1] == '(':
                    self.operator_stack.pop()
                if self.operator_stack and self.operator_stack[-1] in self.functions:
                    self.output_queue.append(self.operator_stack.pop())

        while self.operator_stack:
            if self.operator_stack[-1] == '(':
                raise ValueError("Mismatched parentheses")
            self.output_queue.append(self.operator_stack.pop())

    def _evaluate_rpn(self):
        """
        Evaluates the postfix expression (RPN).
        """
        stack = []
        for token in self.output_queue:
            if self._is_number(token):
                stack.append(float(token))
            elif token in self.precedence:
                if len(stack) < 2:
                    raise ValueError("Invalid expression format")
                right_operand = stack.pop()
                left_operand = stack.pop()
                if token == '+':
                    stack.append(left_operand + right_operand)
                elif token == '-':
                    stack.append(left_operand - right_operand)
                elif token == '*':
                    stack.append(left_operand * right_operand)
                elif token == '/':
                    if right_operand == 0:
                        raise ValueError("Division by zero")
                    stack.append(left_operand / right_operand)
                elif token == '^':
                    stack.append(left_operand ** right_operand)
            elif token in self.functions:
                if not stack:
                    raise ValueError("Invalid expression format for function")
                operand = stack.pop()
                if token == 'sin':
                    stack.append(math.sin(math.radians(operand)))
                elif token == 'cos':
                    stack.append(math.cos(math.radians(operand)))
                elif token == 'tan':
                    stack.append(math.tan(math.radians(operand)))
                elif token == 'log':
                    if operand <= 0:
                        raise ValueError("Logarithm of non-positive number")
                    stack.append(math.log10(operand))
                elif token == 'sqrt':
                    if operand < 0:
                        raise ValueError("Square root of negative number")
                    stack.append(math.sqrt(operand))

        if len(stack) != 1:
            raise ValueError("Invalid expression")
        return stack[0]

    def _is_number(self, s):
        """
        Checks if a string is a valid number.
        """
        try:
            float(s)
            return True
        except ValueError:
            return False

    def evaluate(self):
        """
        Main method to tokenize and evaluate the expression.
        """
        from tokenizer import Tokenizer
        tokenizer = Tokenizer(self.expression)
        tokens = tokenizer.tokenize()
        
        # Adjust for unary minus at the beginning of the expression or after an operator/paren.
        # This is a common and important fix for RPN calculators.
        if tokens:
            adjusted_tokens = []
            if tokens[0] == '-':
                adjusted_tokens.append('0')
            for i, token in enumerate(tokens):
                if token == '-' and i > 0 and tokens[i-1] in self.precedence.keys() or tokens[i-1] == '(':
                    adjusted_tokens.append('0')
                adjusted_tokens.append(token)
            tokens = adjusted_tokens

        self._shunting_yard(tokens)
        return self._evaluate_rpn()
