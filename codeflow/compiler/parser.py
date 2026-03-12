"""
Parser Module — FIXED & WORKING
"""

from .lexer import Token, TokenType, LexerError
from .ast_nodes import *
from typing import List, Optional

class ParseError(Exception):
    def __init__(self, message: str, line: int, column: int):
        self.message = message
        self.line = line
        self.column = column
        super().__init__(f"Line {line}:{column} - {message}")

class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.current = 0

    def parse(self) -> ProgramNode:
        functions = []
        while not self._is_at_end():
            functions.append(self._function())
        return ProgramNode(functions)

    def _is_at_end(self) -> bool:
        return self._peek().type == TokenType.EOF

    def _advance(self) -> Token:
        if not self._is_at_end():
            self.current += 1
        return self.tokens[self.current - 1]

    def _peek(self) -> Token:
        return self.tokens[self.current]

    def _peek_next(self) -> Token:
        if self.current + 1 >= len(self.tokens):
            return self.tokens[-1]
        return self.tokens[self.current + 1]

    def _match(self, *types: TokenType) -> bool:
        for type in types:
            if self._peek().type == type:
                return True
        return False

    def _consume(self, type: TokenType, message: str) -> Token:
        if self._peek().type == type:
            return self._advance()
        raise ParseError(message, self._peek().line, self._peek().column)

    def _function(self) -> FunctionNode:
        self._consume(TokenType.FUNCTION, "Expected 'function' keyword")
        name = self._consume(TokenType.IDENT, "Expected function name").value
        self._consume(TokenType.LPAREN, "Expected '(' after function name")
        
        params = []
        if not self._match(TokenType.RPAREN):
            params.append(self._param())
            while self._match(TokenType.COMMA):
                self._advance()
                params.append(self._param())
        
        self._consume(TokenType.RPAREN, "Expected ')' after parameters")
        
        return_type = "int"
        if self._match(TokenType.COLON):
            self._advance()
            return_type = self._type_name()

        body = self._block()
        return FunctionNode(name, params, body, return_type)

    def _param(self) -> ParamNode:
        name = self._consume(TokenType.IDENT, "Expected parameter name").value
        self._consume(TokenType.COLON, "Expected ':' after parameter name")
        type = self._type_name()
        return ParamNode(name, type)

    def _type_name(self) -> str:
        if self._match(TokenType.INT):
            token = self._advance()
            if self._match(TokenType.LBRACKET):
                self._advance()
                size = self._consume(TokenType.NUMBER, "Expected array size").value
                self._consume(TokenType.RBRACKET, "Expected ']'")
                return f"int[{size}]"
            return "int"
        elif self._match(TokenType.BOOL):
            self._advance()
            return "bool"
        elif self._match(TokenType.STRING_TYPE):
            self._advance()
            return "string"
        else:
            token = self._consume(TokenType.IDENT, "Expected variable type")
            return token.value

    def _block(self) -> BlockNode:
        self._consume(TokenType.LBRACE, "Expected '{'")
        statements = []
        while not self._match(TokenType.RBRACE) and not self._is_at_end():
            statements.append(self._statement())
        self._consume(TokenType.RBRACE, "Expected '}'")
        return BlockNode(statements)

    def _statement(self) -> ASTNode:
        if self._match(TokenType.LET):
            return self._var_decl()
        if self._match(TokenType.IF):
            return self._if_stmt()
        if self._match(TokenType.WHILE):
            return self._while_stmt()
        if self._match(TokenType.FOR):
            return self._for_stmt()
        if self._match(TokenType.RETURN):
            return self._return_stmt()
        if self._match(TokenType.PRINT):
            return self._print_stmt()
        
        if self._match(TokenType.IDENT):
            if self._peek_next().type == TokenType.EQUAL:
                return self._assign_stmt()
        
        if self._match(TokenType.IDENT):
            if self._peek_next().type == TokenType.LBRACKET:
                return self._array_assign_stmt()
        
        if self._match(TokenType.IDENT):
            expr = self._expression()
            if self._match(TokenType.SEMICOLON):
                self._advance()
                return ExpressionStmtNode(expr)
        
        raise ParseError("Unexpected token", self._peek().line, self._peek().column)

    def _var_decl(self) -> VarDeclNode:
        self._advance()
        name = self._consume(TokenType.IDENT, "Expected variable name").value
        self._consume(TokenType.COLON, "Expected ':' after variable name")
        type = self._type_name()
        
        value = None
        if self._match(TokenType.EQUAL):
            self._advance()
            value = self._expression()
        
        self._consume(TokenType.SEMICOLON, "Expected ';' after declaration")
        return VarDeclNode(name, type, value)

    def _assign_stmt(self) -> AssignNode:
        name = self._advance().value
        self._consume(TokenType.EQUAL, "Expected '='")
        value = self._expression()
        self._consume(TokenType.SEMICOLON, "Expected ';'")
        return AssignNode(name, value)

    def _array_assign_stmt(self) -> ArrayAssignNode:
        name = self._advance().value
        self._consume(TokenType.LBRACKET, "Expected '['")
        index = self._expression()
        self._consume(TokenType.RBRACKET, "Expected ']'")
        self._consume(TokenType.EQUAL, "Expected '='")
        value = self._expression()
        self._consume(TokenType.SEMICOLON, "Expected ';'")
        return ArrayAssignNode(name, index, value)

    def _if_stmt(self) -> IfNode:
        self._advance()
        self._consume(TokenType.LPAREN, "Expected '('")
        condition = self._expression()
        self._consume(TokenType.RPAREN, "Expected ')'")
        then_block = self._block()
        else_block = None
        if self._match(TokenType.ELSE):
            self._advance()
            else_block = self._block()
        return IfNode(condition, then_block, else_block)

    def _while_stmt(self) -> WhileNode:
        self._advance()
        self._consume(TokenType.LPAREN, "Expected '('")
        condition = self._expression()
        self._consume(TokenType.RPAREN, "Expected ')'")
        body = self._block()
        return WhileNode(condition, body)

    def _for_stmt(self) -> ForLoopNode:
        """Parse for loop: for (init; condition; update) { body }"""
        self._advance()
        self._consume(TokenType.LPAREN, "Expected '(' after 'for'")
        
        # ========== INITIALIZATION ==========
        init = None
        if not self._match(TokenType.SEMICOLON):
            if self._match(TokenType.LET):
                # Variable declaration: let i: int = 0;
                init = self._var_decl()
                # _var_decl() already consumed the semicolon
            else:
                # Assignment: i = 0
                name = self._consume(TokenType.IDENT, "Expected variable name").value
                self._consume(TokenType.EQUAL, "Expected '=' in for init")
                value = self._expression()
                init = AssignNode(name, value)
                self._consume(TokenType.SEMICOLON, "Expected ';' after init")
        else:
            # Empty init: for (; condition; update)
            self._advance()
        
        # ========== CONDITION ==========
        condition = None
        if not self._match(TokenType.SEMICOLON):
            condition = self._expression()
        self._consume(TokenType.SEMICOLON, "Expected ';' after condition")
        
        # ========== UPDATE ==========
        update = None
        if not self._match(TokenType.RPAREN):
            # Assignment: i = i + 1
            name = self._consume(TokenType.IDENT, "Expected variable name").value
            self._consume(TokenType.EQUAL, "Expected '=' in for update")
            value = self._expression()
            update = AssignNode(name, value)
        self._consume(TokenType.RPAREN, "Expected ')' after update")
        
        # ========== BODY ==========
        body = self._block()
        
        return ForLoopNode(init, condition, update, body) 
    def _return_stmt(self) -> ReturnNode:
        self._advance()
        value = None
        if not self._match(TokenType.SEMICOLON):
            value = self._expression()
        self._consume(TokenType.SEMICOLON, "Expected ';'")
        return ReturnNode(value)

    def _print_stmt(self) -> PrintNode:
        self._advance()
        self._consume(TokenType.LPAREN, "Expected '('")
        args = []
        if not self._match(TokenType.RPAREN):
            args.append(self._expression())
            while self._match(TokenType.COMMA):
                self._advance()
                args.append(self._expression())
        self._consume(TokenType.RPAREN, "Expected ')'")
        self._consume(TokenType.SEMICOLON, "Expected ';'")
        return PrintNode(args)

    # ========== EXPRESSION PARSING (FIXED PRECEDENCE) ==========
    
    def _expression(self) -> ASTNode:
        return self._or_expression()
    
    def _or_expression(self) -> ASTNode:
        """Handle || operator (lowest precedence)"""
        expr = self._and_expression()
        while self._match(TokenType.OR_OR):
            op = self._advance().value
            right = self._and_expression()
            expr = BooleanOpNode('||', expr, right)
        return expr
    
    def _and_expression(self) -> ASTNode:
        """Handle && operator"""
        expr = self._equality()
        while self._match(TokenType.AND_AND):
            op = self._advance().value
            right = self._equality()
            expr = BooleanOpNode('&&', expr, right)
        return expr

    def _equality(self) -> ASTNode:
        """Handle == and != operators"""
        expr = self._comparison()
        while self._match(TokenType.EQUAL_EQUAL, TokenType.BANG_EQUAL):
            op = self._advance().value
            right = self._comparison()
            expr = BinaryOpNode(expr, op, right)
        return expr

    def _comparison(self) -> ASTNode:
        """Handle <, >, <=, >= operators"""
        expr = self._term()
        while self._match(TokenType.LESS, TokenType.GREATER, TokenType.LESS_EQUAL, TokenType.GREATER_EQUAL):
            op = self._advance().value
            right = self._term()
            expr = BinaryOpNode(expr, op, right)
        return expr

    def _term(self) -> ASTNode:
        """Handle + and - operators"""
        expr = self._factor()
        while self._match(TokenType.PLUS, TokenType.MINUS):
            op = self._advance().value
            right = self._factor()
            expr = BinaryOpNode(expr, op, right)
        return expr

    def _factor(self) -> ASTNode:
        """Handle * and / operators"""
        expr = self._unary()
        while self._match(TokenType.STAR, TokenType.SLASH):
            op = self._advance().value
            right = self._unary()
            expr = BinaryOpNode(expr, op, right)
        return expr

    def _unary(self) -> ASTNode:
        """Handle ! and - unary operators"""
        if self._match(TokenType.BANG):
            self._advance()
            operand = self._unary()
            return BooleanOpNode('!', operand, None)
        
        if self._match(TokenType.MINUS):
            self._advance()
            operand = self._unary()
            return BinaryOpNode(LiteralNode("0", "int"), "-", operand)
        
        return self._call()

    def _call(self) -> ASTNode:
        """Handle function calls"""
        expr = self._primary()
        
        while self._match(TokenType.LPAREN):
            self._advance()
            args = []
            if not self._match(TokenType.RPAREN):
                args.append(self._expression())
                while self._match(TokenType.COMMA):
                    self._advance()
                    args.append(self._expression())
            self._consume(TokenType.RPAREN, "Expected ')' after arguments")
            expr = CallNode(expr, args)
        
        return expr

    def _primary(self) -> ASTNode:
        """Handle literals, variables, and parenthesized expressions"""
        if self._match(TokenType.NUMBER):
            return LiteralNode(self._advance().value, "int")
        if self._match(TokenType.STRING):
            return LiteralNode(self._advance().value, "string")
        if self._match(TokenType.TRUE):
            self._advance()
            return LiteralNode("1", "bool")
        if self._match(TokenType.FALSE):
            self._advance()
            return LiteralNode("0", "bool")
        if self._match(TokenType.IDENT):
            token = self._advance()
            if self._match(TokenType.LBRACKET):
                self._advance()
                index = self._expression()
                self._consume(TokenType.RBRACKET, "Expected ']'")
                return ArrayAccessNode(token.value, index)
            return VariableNode(token.value)
        if self._match(TokenType.LPAREN):
            self._advance()
            expr = self._expression()
            self._consume(TokenType.RPAREN, "Expected ')'")
            return expr
        
        raise ParseError("Unexpected token in expression", self._peek().line, self._peek().column)