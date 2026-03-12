"""
Code Generator — FIXED & WORKING
"""

from .ast_nodes import *
from typing import List, Dict

class CodeGenerationError(Exception):
    pass

class CodeGenerator:
    def __init__(self):
        self.output: List[str] = []
        self.indent_level = 0
        self.variable_types: Dict[str, str] = {}

    def generate(self, program: ProgramNode) -> str:
        self.output = []
        self.variable_types = {}
        self._emit("#include <stdio.h>")
        self._emit("#include <string.h>")
        self._emit("")
        
        for func in program.functions:
            self._generate_function(func)
        
        return "\n".join(self.output)

    def _emit(self, line: str):
        self.output.append("    " * self.indent_level + line)

    def _generate_function(self, func: FunctionNode):
        c_return = "int"
        c_params = ", ".join([f"int {p.name}" for p in func.params])
        
        self._emit(f"{c_return} {func.name}({c_params}) {{")
        self.indent_level += 1
        
        for stmt in func.body.statements:
            self._generate_statement(stmt)
        
        self.indent_level -= 1
        self._emit("}")
        self._emit("")

    def _generate_statement(self, stmt: ASTNode):
        if isinstance(stmt, ForLoopNode):
            # Desugar for loop to while loop
            statements = []
            if stmt.init:
                statements.append(stmt.init)
            
            while_body = list(stmt.body.statements)
            while_body.append(stmt.update)
            
            while_stmt = WhileNode(stmt.condition, BlockNode(while_body))
            statements.append(while_stmt)
            
            for s in statements:
                self._generate_statement(s)
            return
        
        if isinstance(stmt, VarDeclNode):
            self.variable_types[stmt.name] = stmt.type
            val = self._generate_expression(stmt.value) if stmt.value else "0"
            if '[' in stmt.type:
                base_type = stmt.type.split('[')[0]
                size = stmt.type.split('[')[1].rstrip(']')
                self._emit(f"{base_type} {stmt.name}[{size}];")
            elif stmt.type == "string":
                self._emit(f"char* {stmt.name} = {val};")
            else:
                self._emit(f"int {stmt.name} = {val};")
                
        elif isinstance(stmt, AssignNode):
            val = self._generate_expression(stmt.value)
            self._emit(f"{stmt.name} = {val};")
        elif isinstance(stmt, ArrayAssignNode):
            index = self._generate_expression(stmt.index)
            val = self._generate_expression(stmt.value)
            self._emit(f"{stmt.name}[{index}] = {val};")
        elif isinstance(stmt, IfNode):
            cond = self._generate_expression(stmt.condition)
            self._emit(f"if ({cond}) {{")
            self.indent_level += 1
            for s in stmt.then_block.statements:
                self._generate_statement(s)
            self.indent_level -= 1
            self._emit("}")
            if stmt.else_block:
                self._emit("else {")
                self.indent_level += 1
                for s in stmt.else_block.statements:
                    self._generate_statement(s)
                self.indent_level -= 1
                self._emit("}")
        elif isinstance(stmt, WhileNode):
            cond = self._generate_expression(stmt.condition)
            self._emit(f"while ({cond}) {{")
            self.indent_level += 1
            for s in stmt.body.statements:
                self._generate_statement(s)
            self.indent_level -= 1
            self._emit("}")
        elif isinstance(stmt, ReturnNode):
            val = self._generate_expression(stmt.value) if stmt.value else "0"
            self._emit(f"return {val};")
        elif isinstance(stmt, PrintNode):
            self._generate_print(stmt)
        elif isinstance(stmt, ExpressionStmtNode):
            val = self._generate_expression(stmt.expression)
            self._emit(f"{val};")

    def _generate_print(self, stmt: PrintNode):
        if not stmt.args:
            self._emit('printf("\\n");')
            return
        
        format_parts = []
        values = []
        
        for arg in stmt.args:
            fmt, val = self._get_print_format(arg)
            format_parts.append(fmt)
            values.append(val)
        
        format_str = " ".join(format_parts) + "\\n"
        values_str = ", ".join(values)
        self._emit(f'printf("{format_str}", {values_str});')

    def _get_print_format(self, expr: ASTNode) -> tuple:
        if isinstance(expr, LiteralNode):
            if expr.type == "string":
                return ("%s", f'"{expr.value}"')
            return ("%d", expr.value)
        elif isinstance(expr, VariableNode):
            var_type = self.variable_types.get(expr.name, "int")
            if var_type == "string":
                return ("%s", expr.name)
            return ("%d", expr.name)
        else:
            return ("%d", self._generate_expression(expr))

    def _generate_expression(self, expr: ASTNode) -> str:
        if isinstance(expr, BooleanOpNode):
            if expr.operator == '!':
                operand = self._generate_expression(expr.left)
                return f"(!{operand})"
            elif expr.operator == '&&':
                left = self._generate_expression(expr.left)
                right = self._generate_expression(expr.right)
                return f"({left} && {right})"
            elif expr.operator == '||':
                left = self._generate_expression(expr.left)
                right = self._generate_expression(expr.right)
                return f"({left} || {right})"
        
        if isinstance(expr, BinaryOpNode):
            left = self._generate_expression(expr.left)
            right = self._generate_expression(expr.right)
            return f"({left} {expr.operator} {right})"
        elif isinstance(expr, LiteralNode):
            if expr.type == "string":
                return f'"{expr.value}"'
            return expr.value
        elif isinstance(expr, VariableNode):
            return expr.name
        elif isinstance(expr, ArrayAccessNode):
            index = self._generate_expression(expr.index)
            return f"{expr.name}[{index}]"
        elif isinstance(expr, CallNode):
            func_name = expr.callee.name if isinstance(expr.callee, VariableNode) else "unknown"
            args = ", ".join([self._generate_expression(arg) for arg in expr.args])
            return f"{func_name}({args})"
        return "0"