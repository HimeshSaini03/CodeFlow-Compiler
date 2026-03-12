from .ast_nodes import *
from typing import Dict, List, Optional

class SemanticError(Exception):
    def __init__(self, message: str, line: int = 0):
        self.message = message
        self.line = line
        super().__init__(f"Semantic Error: {message}")

class SymbolTable:
    def __init__(self):
        self.scopes: List[Dict[str, dict]] = [{}]

    def push(self):
        self.scopes.append({})

    def pop(self):
        if len(self.scopes) > 1:
            self.scopes.pop()

    def define(self, name: str, type: str, kind: str):
        if name in self.scopes[-1]:
            raise SemanticError(f"Duplicate declaration '{name}'")
        self.scopes[-1][name] = {'type': type, 'kind': kind}

    def resolve(self, name: str) -> Optional[dict]:
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        return None

class SemanticAnalyzer:
    def __init__(self):
        self.symbol_table = SymbolTable()
        self.errors: List[SemanticError] = []

    def analyze(self, program: ProgramNode):
        for func in program.functions:
            self.symbol_table.define(func.name, func.return_type, 'function')
        
        for func in program.functions:
            self._analyze_function(func)

    def _analyze_function(self, func: FunctionNode):
        self.symbol_table.push()
        try:
            for param in func.params:
                self.symbol_table.define(param.name, param.type, 'parameter')
            self._analyze_block(func.body)
        except SemanticError as e:
            self.errors.append(e)
        finally:
            self.symbol_table.pop()

    def _analyze_block(self, block: BlockNode):
        for stmt in block.statements:
            self._analyze_statement(stmt)

    def _analyze_statement(self, stmt: ASTNode):
        if isinstance(stmt, VarDeclNode):
            self._analyze_var_decl(stmt)
        elif isinstance(stmt, AssignNode):
            self._analyze_assign(stmt)
        elif isinstance(stmt, ArrayAssignNode):
            self._analyze_array_assign(stmt)
        elif isinstance(stmt, IfNode):
            self._analyze_if(stmt)
        elif isinstance(stmt, WhileNode):
            self._analyze_while(stmt)
        elif isinstance(stmt, ReturnNode):
            self._analyze_return(stmt)
        elif isinstance(stmt, PrintNode):
            self._analyze_print(stmt)
        elif isinstance(stmt, ExpressionStmtNode):
            self._analyze_expression(stmt.expression)

    def _analyze_var_decl(self, stmt: VarDeclNode):
        self.symbol_table.define(stmt.name, stmt.type, 'variable')
        if stmt.value:
            val_type = self._get_expression_type(stmt.value)
            if val_type and val_type != stmt.type:
                if not (stmt.type == "bool" and val_type == "int"):
                    self.errors.append(SemanticError(f"Type mismatch: cannot assign {val_type} to {stmt.type}"))
            self._analyze_expression(stmt.value)

    def _analyze_assign(self, stmt: AssignNode):
        symbol = self.symbol_table.resolve(stmt.name)
        if not symbol:
            raise SemanticError(f"Undeclared variable '{stmt.name}'")
        
        if '[' in symbol['type']:
            raise SemanticError(f"Cannot assign to array variable '{stmt.name}' directly. Use index.")
        
        val_type = self._get_expression_type(stmt.value)
        if val_type and val_type != symbol['type']:
             if not (symbol['type'] == "bool" and val_type == "int"):
                self.errors.append(SemanticError(f"Type mismatch: cannot assign {val_type} to {symbol['type']}"))
        self._analyze_expression(stmt.value)

    def _analyze_array_assign(self, stmt: ArrayAssignNode):
        symbol = self.symbol_table.resolve(stmt.name)
        if not symbol:
            raise SemanticError(f"Undeclared array '{stmt.name}'")
        
        if '[' not in symbol['type']:
            raise SemanticError(f"Variable '{stmt.name}' is not an array")
        
        index_type = self._get_expression_type(stmt.index)
        if index_type and index_type != "int":
            raise SemanticError(f"Array index must be int, got {index_type}")
        
        val_type = self._get_expression_type(stmt.value)
        array_base_type = symbol['type'].split('[')[0]
        if val_type and val_type != array_base_type:
            self.errors.append(SemanticError(f"Type mismatch: cannot assign {val_type} to {array_base_type} array"))
        
        self._analyze_expression(stmt.index)
        self._analyze_expression(stmt.value)

    def _analyze_if(self, stmt: IfNode):
        self._analyze_expression(stmt.condition)
        self._analyze_block(stmt.then_block)
        if stmt.else_block:
            self._analyze_block(stmt.else_block)

    def _analyze_while(self, stmt: WhileNode):
        self._analyze_expression(stmt.condition)
        self._analyze_block(stmt.body)

    def _analyze_return(self, stmt: ReturnNode):
        if stmt.value:
            self._analyze_expression(stmt.value)

    def _analyze_print(self, stmt: PrintNode):
        for arg in stmt.args:
            self._analyze_expression(arg)

    def _analyze_expression(self, expr: ASTNode):
        if isinstance(expr, BinaryOpNode):
            self._analyze_expression(expr.left)
            self._analyze_expression(expr.right)
        elif isinstance(expr, VariableNode):
            symbol = self.symbol_table.resolve(expr.name)
            if not symbol:
                raise SemanticError(f"Undeclared variable '{expr.name}'")
        elif isinstance(expr, ArrayAccessNode):
            symbol = self.symbol_table.resolve(expr.name)
            if not symbol:
                raise SemanticError(f"Undeclared array '{expr.name}'")
            if '[' not in symbol['type']:
                raise SemanticError(f"Variable '{expr.name}' is not an array")
            index_type = self._get_expression_type(expr.index)
            if index_type and index_type != "int":
                raise SemanticError(f"Array index must be int, got {index_type}")
            self._analyze_expression(expr.index)
        elif isinstance(expr, LiteralNode):
            pass
        elif isinstance(expr, CallNode):
            if isinstance(expr.callee, VariableNode):
                symbol = self.symbol_table.resolve(expr.callee.name)
                if not symbol:
                    raise SemanticError(f"Undeclared function '{expr.callee.name}'")
                if symbol['kind'] != 'function':
                    raise SemanticError(f"'{expr.callee.name}' is not a function")
            self._analyze_expression(expr.callee)
            for arg in expr.args:
                self._analyze_expression(arg)

    def _get_expression_type(self, expr: ASTNode) -> Optional[str]:
        if isinstance(expr, LiteralNode):
            return expr.type
        elif isinstance(expr, VariableNode):
            symbol = self.symbol_table.resolve(expr.name)
            return symbol['type'] if symbol else None
        elif isinstance(expr, ArrayAccessNode):
            symbol = self.symbol_table.resolve(expr.name)
            if symbol and '[' in symbol['type']:
                return symbol['type'].split('[')[0]
            return None
        elif isinstance(expr, BinaryOpNode):
            return "int"
        elif isinstance(expr, CallNode):
            return "int"
        return None