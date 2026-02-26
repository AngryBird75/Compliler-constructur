import re

class Token:
    def __init__(self, type_, value):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"{self.type}:{self.value}"


class Lexer:
    # ----------------- Token Spec -----------------
    TOKEN_SPEC = [
        # Keywords (C++ reserved words)
        ('KEYWORD', r'\b(int|float|double|char|bool|if|else|for|while|return|void|class|struct|true|false)\b'),

        # Identifiers
        ('ID', r'[a-zA-Z_][a-zA-Z0-9_]*'),

        # Literals
        ('NUMBER', r'\d+(\.\d+)?'),           # int or float
        ('CHAR', r"'.'"),                     # char literal
        ('STRING', r'"[^"]*"'),               # string literal
        ('BOOL', r'\b(true|false)\b'),

        # Operators
        ('PLUS', r'\+'), ('MINUS', r'-'),
        ('MUL', r'\*'), ('DIV', r'/'),
        ('MOD', r'%'), ('ASSIGN', r'='),
        ('EQ', r'=='), ('NE', r'!='), ('GT', r'>'), ('LT', r'<'), ('GE', r'>='), ('LE', r'<='),
        ('AND', r'&&'), ('OR', r'\|\|'), ('NOT', r'!'),
        ('PLUS_ASSIGN', r'\+='), ('MINUS_ASSIGN', r'-='), ('MUL_ASSIGN', r'\*='), ('DIV_ASSIGN', r'/='),

        # Punctuators
        ('SEMICOLON', r';'),
        ('LPAREN', r'\('), ('RPAREN', r'\)'),
        ('LBRACE', r'\{'), ('RBRACE', r'\}'),
        ('LBRACKET', r'\['), ('RBRACKET', r'\]'),
        ('COMMA', r','), ('COLON', r':'), ('DOT', r'\.'),
        ('SHIFT', r'<<'),

        # Comments (ignored)
        ('COMMENT', r'//.*?$'),             # single line
        ('MCOMMENT', r'/\*.*?\*/'),         # multi-line

        # Whitespace (ignored)
        ('SKIP', r'[ \t\n]+'),

        # Anything else
        ('MISMATCH', r'.'),
    ]

    def __init__(self, code):
        self.code = code

    # ----------------- Lexer -----------------
    def tokenize(self):
        token_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in self.TOKEN_SPEC)
        tokens = []
        for mo in re.finditer(token_regex, self.code, re.DOTALL | re.MULTILINE):
            kind = mo.lastgroup
            value = mo.group()

            if kind in ('SKIP', 'COMMENT', 'MCOMMENT'):
                continue  # ignore whitespace & comments

            elif kind == 'NUMBER':
                if '.' in value:
                    tokens.append(Token(kind, float(value)))
                else:
                    tokens.append(Token(kind, int(value)))

            elif kind in ('CHAR', 'STRING', 'ID', 'KEYWORD', 'BOOL', 'ASSIGN', 'PLUS', 'MINUS', 'MUL',
                          'DIV', 'MOD', 'EQ', 'NE', 'GT', 'LT', 'GE', 'LE', 'AND', 'OR', 'NOT',
                          'PLUS_ASSIGN', 'MINUS_ASSIGN', 'MUL_ASSIGN', 'DIV_ASSIGN',
                          'SEMICOLON', 'LPAREN', 'RPAREN', 'LBRACE', 'RBRACE', 'LBRACKET', 'RBRACKET',
                          'COMMA', 'COLON', 'DOT', 'SHIFT'):
                tokens.append(Token(kind, value))
            elif kind == 'MISMATCH':
                raise RuntimeError(f"Unexpected token: {value}")
        return tokens
