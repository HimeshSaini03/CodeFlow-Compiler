import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from compiler.lexer import Lexer, TokenType

class TestLexer(unittest.TestCase):
    def test_keywords(self):
        lexer = Lexer("function let if")
        tokens = lexer.scan()
        self.assertEqual(tokens[0].type, TokenType.FUNCTION)
        self.assertEqual(tokens[1].type, TokenType.LET)
        self.assertEqual(tokens[2].type, TokenType.IF)

    def test_numbers(self):
        lexer = Lexer("10 20 30")
        tokens = lexer.scan()
        self.assertEqual(tokens[0].value, "10")
        self.assertEqual(tokens[1].value, "20")

    def test_operators(self):
        lexer = Lexer("+ - * / =")
        tokens = lexer.scan()
        self.assertEqual(tokens[0].type, TokenType.PLUS)
        self.assertEqual(tokens[4].type, TokenType.EQUAL)

if __name__ == "__main__":
    unittest.main()