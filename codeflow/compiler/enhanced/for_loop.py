"""
For Loop Desugaring Module
Converts: for (i=0; i<10; i=i+1) { }
To:       i=0; while(i<10) { ...; i=i+1; }
"""

from compiler.ast_nodes import ASTNode, BlockNode, WhileNode, VarDeclNode, AssignNode
from typing import Optional, List


class ForLoopNode(ASTNode):
    """AST Node for For Loop (before desugaring)"""
    
    def __init__(self, init: Optional[ASTNode], condition: ASTNode, 
                 update: ASTNode, body: BlockNode):
        self.init = init      # Initialization (e.g., i = 0)
        self.condition = condition  # Condition (e.g., i < 10)
        self.update = update  # Update (e.g., i = i + 1)
        self.body = body      # Loop body
    
    def __repr__(self):
        return f"ForLoop(init={self.init}, cond={self.condition}, update={self.update})"


class ForLoopDesugarer:
    """Converts ForLoopNode to WhileNode + statements"""
    
    def desugar(self, for_loop: ForLoopNode) -> List[ASTNode]:
        """
        Transform for loop into equivalent while loop structure.
        
        Original:
            for (init; condition; update) { body }
        
        Transformed:
            init;
            while (condition) {
                body;
                update;
            }
        """
        statements = []
        
        # 1. Add initialization (if present)
        if for_loop.init:
            statements.append(for_loop.init)
        
        # 2. Create while loop with condition
        while_body_statements = list(for_loop.body.statements)
        
        # 3. Add update statement at end of loop body
        while_body_statements.append(for_loop.update)
        
        # 4. Create new while node
        while_loop = WhileNode(
            condition=for_loop.condition,
            body=BlockNode(while_body_statements)
        )
        
        statements.append(while_loop)
        
        return statements
    
    def validate(self, for_loop: ForLoopNode) -> tuple:
        """Validate for loop structure before desugaring"""
        errors = []
        
        if not for_loop.condition:
            errors.append("For loop must have a condition")
        
        if not for_loop.update:
            errors.append("For loop must have an update expression")
        
        return (len(errors) == 0, errors)