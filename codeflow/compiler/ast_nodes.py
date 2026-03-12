from abc import ABC
from dataclasses import dataclass
from typing import List, Optional

class ASTNode(ABC):
    pass

@dataclass
class ProgramNode(ASTNode):
    functions: List['FunctionNode']

@dataclass
class FunctionNode(ASTNode):
    name: str
    params: List['ParamNode']
    body: 'BlockNode'
    return_type: str

@dataclass
class ParamNode(ASTNode):
    name: str
    type: str

@dataclass
class BlockNode(ASTNode):
    statements: List[ASTNode]

@dataclass
class VarDeclNode(ASTNode):
    name: str
    type: str
    value: Optional[ASTNode]

@dataclass
class AssignNode(ASTNode):
    name: str
    value: ASTNode

@dataclass
class ArrayAssignNode(ASTNode):
    name: str
    index: ASTNode
    value: ASTNode

@dataclass
class IfNode(ASTNode):
    condition: ASTNode
    then_block: BlockNode
    else_block: Optional[BlockNode]

@dataclass
class WhileNode(ASTNode):
    condition: ASTNode
    body: BlockNode

@dataclass
class ForLoopNode(ASTNode):          # NEW: For Loop Node
    init: Optional[ASTNode]
    condition: ASTNode
    update: ASTNode
    body: BlockNode

@dataclass
class BooleanOpNode(ASTNode):         # NEW: Boolean Operator Node
    operator: str
    left: ASTNode
    right: Optional[ASTNode]

@dataclass
class ReturnNode(ASTNode):
    value: Optional[ASTNode]

@dataclass
class PrintNode(ASTNode):
    args: List[ASTNode]

@dataclass
class BinaryOpNode(ASTNode):
    left: ASTNode
    operator: str
    right: ASTNode

@dataclass
class LiteralNode(ASTNode):
    value: str
    type: str

@dataclass
class VariableNode(ASTNode):
    name: str

@dataclass
class ArrayAccessNode(ASTNode):
    name: str
    index: ASTNode

@dataclass
class CallNode(ASTNode):
    callee: ASTNode
    args: List[ASTNode]

@dataclass
class ExpressionStmtNode(ASTNode):
    expression: ASTNode
    
@dataclass
class ForLoopNode(ASTNode):
    """For loop AST node"""
    init: Optional[ASTNode]
    condition: ASTNode
    update: ASTNode
    body: BlockNode

@dataclass
class BooleanOpNode(ASTNode):
    """Boolean operator AST node (&&, ||, !)"""
    operator: str
    left: ASTNode
    right: Optional[ASTNode]