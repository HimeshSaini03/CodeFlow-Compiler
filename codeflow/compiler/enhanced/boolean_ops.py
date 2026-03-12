"""
Boolean Operators Module
Adds support for: && (AND), || (OR), ! (NOT)
"""

from compiler.ast_nodes import ASTNode, LiteralNode, BinaryOpNode
from typing import Optional


class BooleanOpNode(ASTNode):
    """AST Node for Boolean Operations"""
    
    def __init__(self, operator: str, left: ASTNode, right: Optional[ASTNode] = None):
        self.operator = operator  # '&&', '||', or '!'
        self.left = left          # Left operand
        self.right = right        # Right operand (None for ! NOT)
    
    def __repr__(self):
        if self.operator == '!':
            return f"BooleanOp(!{self.left})"
        return f"BooleanOp({self.left} {self.operator} {self.right})"


class BooleanOperatorHandler:
    """Handles boolean operator semantics and code generation"""
    
    OPERATORS = {
        '&&': '&&',   # Logical AND
        '||': '||',   # Logical OR
        '!': '!'      # Logical NOT
    }
    
    def validate(self, node: BooleanOpNode) -> tuple:
        """Validate boolean operation"""
        errors = []
        
        if node.operator in ['&&', '||']:
            if not node.left or not node.right:
                errors.append(f"Operator {node.operator} requires two operands")
        elif node.operator == '!':
            if not node.left:
                errors.append("Operator ! requires one operand")
            if node.right:
                errors.append("Operator ! takes only one operand")
        
        return (len(errors) == 0, errors)
    
    def to_c_operator(self, op: str) -> str:
        """Convert CodeFlow boolean operator to C operator"""
        return self.OPERATORS.get(op, op)
    
    def evaluate_static(self, node: BooleanOpNode) -> Optional[str]:
        """
        Evaluate boolean expression at compile time if possible.
        Returns '0' or '1' if can be statically evaluated, None otherwise.
        """
        if node.operator == '!':
            if isinstance(node.left, LiteralNode):
                val = node.left.value
                return '0' if val != '0' else '1'
        
        elif node.operator == '&&':
            if isinstance(node.left, LiteralNode) and isinstance(node.right, LiteralNode):
                left_val = node.left.value != '0'
                right_val = node.right.value != '0'
                return '1' if (left_val and right_val) else '0'
        
        elif node.operator == '||':
            if isinstance(node.left, LiteralNode) and isinstance(node.right, LiteralNode):
                left_val = node.left.value != '0'
                right_val = node.right.value != '0'
                return '1' if (left_val or right_val) else '0'
        
        return None