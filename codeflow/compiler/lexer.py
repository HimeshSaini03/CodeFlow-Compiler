"""
Lexer Module — FIXED & WORKING
"""

from dataclasses import dataclass
from enum import Enum, auto
from typing import List, Optional


class TokenType(Enum):
    NUMBER = auto()
    STRING = auto()
    IDENT = auto()
    
    FUNCTION = auto()
    LET = auto()
    IF = auto()
    ELSE = auto()
    WHILE = auto()
    FOR = auto()
    RETURN = auto()
    PRINT = auto()
    TRUE = auto()
    FALSE = auto()
    INT = auto()
    BOOL = auto()
    STRING_TYPE = auto()
    
    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()
    EQUAL = auto()
    EQUAL_EQUAL = auto()
    BANG_EQUAL = auto()
    BANG = auto()
    LESS = auto()
    GREATER = auto()
    LESS_EQUAL = auto()
    GREATER_EQUAL = auto()
    AND_AND = auto()
    OR_OR = auto()
    
    LPAREN = auto()
    RPAREN = auto()
    LBRACE = auto()
    RBRACE = auto()
    LBRACKET = auto()
    RBRACKET = auto()
    COLON = auto()
    SEMICOLON = auto()
    COMMA = auto()
    
    EOF = auto()
    ERROR = auto()


@dataclass
class Token:
    type: TokenType
    value: str
    line: int
    column: int


class LexerError(Exception):
    def __init__(self, message: str, line: int, column: int):
        self.message = message
        self.line = line
        self.column = column
        super().__init__(f"Line {line}:{column} - {message}")


class Lexer:
    KEYWORDS = {
        'function': TokenType.FUNCTION,
        'let': TokenType.LET,
        'if': TokenType.IF,
        'else': TokenType.ELSE,
        'while': TokenType.WHILE,
        'for': TokenType.FOR,
        'return': TokenType.RETURN,
        'print': TokenType.PRINT,
        'true': TokenType.TRUE,
        'false': TokenType.FALSE,
        'int': TokenType.INT,
        'bool': TokenType.BOOL,
        'string': TokenType.STRING_TYPE,
    }

    def __init__(self, source: str):
        self.source = source
        self.tokens: List[Token] = []
        self.start = 0
        self.current = 0
        self.line = 1
        self.column = 1

    def scan(self) -> List[Token]:
        while not self._is_at_end():
            self.start = self.current
            self._scan_token()
        self.tokens.append(Token(TokenType.EOF, "", self.line, self.column))
        return self.tokens

    def _is_at_end(self) -> bool:
        return self.current >= len(self.source)

    def _advance(self) -> str:
        char = self.source[self.current]
        self.current += 1
        self.column += 1
        if char == '\n':
            self.line += 1
            self.column = 1
        return char

    def _peek(self) -> str:
        if self._is_at_end():
            return '\0'
        return self.source[self.current]

    def _match(self, expected: str) -> bool:
        if self._is_at_end():
            return False
        if self.source[self.current] != expected:
            return False
        self._advance()
        return True

    def _scan_token(self):
        char = self._advance()
        
        if char == ' ' or char == '\t' or char == '\r':
            return
        if char == '\n':
            return
        if char == '/' and self._peek() == '/':
            while self._peek() != '\n' and not self._is_at_end():
                self._advance()
            return

        if char == '+':
            self._add_token(TokenType.PLUS)
        elif char == '-':
            self._add_token(TokenType.MINUS)
        elif char == '*':
            self._add_token(TokenType.STAR)
        elif char == '/':
            self._add_token(TokenType.SLASH)
        elif char == '=':
            if self._match('='):
                self._add_token(TokenType.EQUAL_EQUAL)
            else:
                self._add_token(TokenType.EQUAL)
        elif char == '!':
            if self._match('='):
                self._add_token(TokenType.BANG_EQUAL)
            else:
                self._add_token(TokenType.BANG)
        elif char == '<':
            if self._match('='):
                self._add_token(TokenType.LESS_EQUAL)
            else:
                self._add_token(TokenType.LESS)
        elif char == '>':
            if self._match('='):
                self._add_token(TokenType.GREATER_EQUAL)
            else:
                self._add_token(TokenType.GREATER)
        elif char == '&':
            if self._match('&'):
                self._add_token(TokenType.AND_AND)
            else:
                raise LexerError("Expected '&' after '&'", self.line, self.column)
        elif char == '|':
            if self._match('|'):
                self._add_token(TokenType.OR_OR)
            else:
                raise LexerError("Expected '|' after '|'", self.line, self.column)
        elif char == '(':
            self._add_token(TokenType.LPAREN)
        elif char == ')':
            self._add_token(TokenType.RPAREN)
        elif char == '{':
            self._add_token(TokenType.LBRACE)
        elif char == '}':
            self._add_token(TokenType.RBRACE)
        elif char == '[':
            self._add_token(TokenType.LBRACKET)
        elif char == ']':
            self._add_token(TokenType.RBRACKET)
        elif char == ':':
            self._add_token(TokenType.COLON)
        elif char == ';':
            self._add_token(TokenType.SEMICOLON)
        elif char == ',':
            self._add_token(TokenType.COMMA)
        elif char == '"':
            self._string()
        elif char.isdigit():
            self._number()
        elif char.isalpha() or char == '_':
            self._identifier()
        else:
            raise LexerError(f"Unexpected character: {char}", self.line, self.column)

    def _string(self):
        while self._peek() != '"' and not self._is_at_end():
            if self._peek() == '\n':
                raise LexerError("Unterminated string", self.line, self.column)
            self._advance()
        if self._is_at_end():
            raise LexerError("Unterminated string", self.line, self.column)
        self._advance()
        value = self.source[self.start:self.current]
        value = value[1:-1]
        self._add_token(TokenType.STRING, value)

    def _number(self):
        while self._peek().isdigit():
            self._advance()
        value = self.source[self.start:self.current]
        self._add_token(TokenType.NUMBER, value)

    def _identifier(self):
        while self._peek().isalnum() or self._peek() == '_':
            self._advance()
        text = self.source[self.start:self.current]
        token_type = self.KEYWORDS.get(text, TokenType.IDENT)
        self._add_token(token_type, text)

    def _add_token(self, type: TokenType, value: Optional[str] = None):
        if value is None:
            value = self.source[self.start:self.current]
        self.tokens.append(Token(type, value, self.line, self.column))