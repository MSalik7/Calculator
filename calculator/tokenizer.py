import re

class Tokenizer:
    """
    A class to tokenize a mathematical expression string.
    """
    def __init__(self, expression):
        self.expression = expression
        self.tokens = []

    def tokenize(self):
        """
        Splits the expression into a list of numbers, operators, and functions.
        """
        # Regular expression to match numbers (including decimals), operators,
        # parentheses, and scientific functions.
        token_regex = re.compile(
            r'(\d+\.?\d*)|'  # Matches numbers with or without a decimal part
            r'([+\-*/^])|'   # Matches operators +, -, *, /, ^
            r'([()])|'       # Matches parentheses
            r'(sin|cos|tan|log|sqrt)' # Matches scientific functions
        )
        self.tokens = token_regex.findall(self.expression.replace(' ', ''))
        # The regex returns a list of tuples, so we flatten it and remove empty strings.
        self.tokens = [token for sublist in self.tokens for token in sublist if token]
        return self.tokens
