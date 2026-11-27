import re
from collections import Counter

KEYWORDS = {"if", "else", "while", "int", "float"}

TOKEN_SPECIFICATION = [
    ("COMMENT", r"//[^\n]*"), 
    ("NUMBER", r"\d+(\.\d+)?"),
    ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("OPERATOR", r"==|!=|<=|>=|[+\-*/<>]"),
    ("ASSIGNMENT", r"="),
    ("SEPARATOR", r"[;,(){}]"),
    ("WHITESPACE", r"\s+"),
    ("INVALID", r"."),
]


def lexical_analysis(source_code):
    tokens = []
    errors = []

    pattern = "|".join(
        f"(?P<{name}>{regex})"
        for name, regex in TOKEN_SPECIFICATION
    )

    line = 1
    column = 1

    for match in re.finditer(pattern, source_code):
        token_type = match.lastgroup
        lexeme = match.group()

        # Save the starting position of this match
        start_line = line
        start_column = column

        # Ignore comments and whitespace
        if token_type not in ("COMMENT", "WHITESPACE"):

            if token_type == "INVALID":
                errors.append(
                    f"Lexical error: {lexeme!r} "
                    f"at line {start_line}, column {start_column}"
                )

            else:
                # Classify keywords
                if token_type == "IDENTIFIER" and lexeme in KEYWORDS:
                    token_type = "KEYWORD"

                # Distinguish integer and real numbers
                if token_type == "NUMBER":
                    if "." in lexeme:
                        token_type = "REAL"
                    else:
                        token_type = "INTEGER"

                # Store token type, lexeme, and line number
                tokens.append((token_type, lexeme, start_line))

        # Update line and column positions
        if "\n" in lexeme:
            line += lexeme.count("\n")
            column = len(lexeme.rsplit("\n", 1)[-1]) + 1
        else:
            column += len(lexeme)

    # Count tokens of each type
    statistics = Counter(token[0] for token in tokens)

    return tokens, errors, statistics


# Example input
source = """int x = 10; // initialize x
float y = 2.5;"""

tokens, errors, statistics = lexical_analysis(source)

print("TOKENS:")
for token in tokens:
    print(token)

print("\nLEXICAL ERRORS:")
if errors:
    for error in errors:
        print(error)
else:
    print("No lexical errors.")

print("\nTOKEN STATISTICS:")
print("Total tokens:", len(tokens))

for token_type, count in sorted(statistics.items()):
    print(f"{token_type}: {count}")


    # Keywords
def is_keyword(word):
    keywords = ["if", "else", "while", "int", "float"]

    if word in keywords:
        return True
    return False

tests = ["if", "else", "while", "hello", "int", "float"]

for word in tests:
    print(word, "->", is_keyword(word))

#Identifiers
def is_letter(c):
    return ("a" <= c <= "z") or ("A" <= c <= "Z")

def is_digit(c):
    return "0" <= c <= "9"

def is_identifier(word):
    if word == "":
        return False

    if not (is_letter(word[0]) or word[0] == "_"):
        return False

    for c in word[1:]:
        if not (is_letter(c) or is_digit(c) or c == "_"):
            return False

    return True

tests = ["total", "_value", "x2", "2value", "total!", ""]

for word in tests:
    print(word, "->", is_identifier(word))

#Integer Numbers
def is_digit(c):
    return "0" <= c <= "9"

def is_integer(word):
    if word == "":
        return False

    for c in word:
        if not is_digit(c):
            return False

    return True

tests = ["123", "45", "007", "12a", "", "5.5"]

for word in tests:
    print(word, "->", is_integer(word))

#Real Numbers
def is_digit(c):
    return "0" <= c <= "9"

def is_real(word):
    if word == "":
        return False

    if "." not in word:
        return False

    parts = word.split(".")

    if len(parts) != 2:
        return False

    if parts[0] == "" or parts[1] == "":
        return False

    for c in parts[0]:
        if not is_digit(c):
            return False

    for c in parts[1]:
        if not is_digit(c):
            return False

    return True

tests = ["2.5", "3.14", "10", "2.", ".5", "abc", "4.5.6"]

for word in tests:
    print(word, "->", is_real(word))

#Arithmetic Operators
def is_arithmetic_operator(c):
    if c == "+" or c == "-" or c == "*" or c == "/":
        return True

    return False

tests = ["+", "-", "*", "/", "=", "%", "a"]

for c in tests:
    print(c, "->", is_arithmetic_operator(c))


# Relational Operators
def is_relational_operator(op):
    if op == "<" or op == ">":
        return True

    if op == "<=" or op == ">=":
        return True

    if op == "==" or op == "!=":
        return True

    return False

tests = ["<", ">", "<=", ">=", "==", "!=", "=", "+"]

for op in tests:
    print(op, "->", is_relational_operator(op))

#Assignment Operator
def is_assignment_operator(op):
    if op == "=":
        return True

    return False

tests = ["=", "==", "+", "-"]

for op in tests:
    print(op, "->", is_assignment_operator(op))

#Separators
def is_separator(c):
    if c == ";" or c == ",":
        return True

    if c == "(" or c == ")":
        return True

    if c == "{" or c == "}":
        return True

    return False

tests = [";", ",", "(", ")", "{", "}", "+", "="]

for c in tests:
    print(c, "->", is_separator(c))