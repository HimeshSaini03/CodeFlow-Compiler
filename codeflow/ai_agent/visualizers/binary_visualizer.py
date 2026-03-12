"""
Binary Visualization Generator
Creates visual representations of binary conversions
"""

from typing import Dict, List, Any
from compiler.ast_nodes import *
from ..knowledge_base.binary_knowledge import BinaryKnowledge


class BinaryVisualizer:
    """Generate binary conversion visualizations"""
    
    def __init__(self):
        self.knowledge = BinaryKnowledge()
    
    def generate(self, ast: ProgramNode) -> Dict[str, Any]:
        """Generate all binary visualizations from AST"""
        # Extract all number literals from AST
        numbers = self._extract_numbers(ast)
        
        visualizations = {
            'success': True,
            'conversions': [],
            'operations': []
        }
        
        for num in numbers:
            conversion = self._generate_conversion(num)
            visualizations['conversions'].append(conversion)
        
        return visualizations
    
    def _extract_numbers(self, node: ASTNode, numbers: List[int] = None) -> List[int]:
        """Extract all number literals from AST"""
        if numbers is None:
            numbers = []
        
        if isinstance(node, LiteralNode) and node.type == "int":
            try:
                numbers.append(int(node.value))
            except:
                pass
        
        # Recursively search children
        for attr in dir(node):
            if not attr.startswith('_'):
                val = getattr(node, attr)
                if isinstance(val, ASTNode):
                    self._extract_numbers(val, numbers)
                elif isinstance(val, list):
                    for item in val:
                        if isinstance(item, ASTNode):
                            self._extract_numbers(item, numbers)
        
        return numbers
    
    def _generate_conversion(self, decimal: int) -> Dict:
        """Generate binary conversion visualization for a number"""
        binary = self.knowledge.decimal_to_binary(decimal)
        breakdown = self.knowledge.get_binary_breakdown(decimal)
        
        return {
            'decimal': decimal,
            'binary': binary,
            'bits': len(binary),
            'breakdown': breakdown,
            'visual': self._create_ascii_visual(decimal, binary, breakdown)
        }
    
    def _create_ascii_visual(self, decimal: int, binary: str, breakdown: List) -> str:
        """Create ASCII art visualization of binary conversion"""
        lines = []
        lines.append(f"  Decimal: {decimal}")
        lines.append(f"  Binary:  {binary}")
        lines.append("")
        lines.append("  Bit Positions:")
        
        # Show bit positions
        bit_line = "  "
        for i, bit in enumerate(binary):
            bit_line += f"┌───┐"
        lines.append(bit_line)
        
        bit_line = "  "
        for i, bit in enumerate(binary):
            bit_line += f"│ {bit} │"
        lines.append(bit_line)
        
        bit_line = "  "
        for i, bit in enumerate(binary):
            bit_line += f"└───┘"
        lines.append(bit_line)
        
        # Show powers
        power_line = "  "
        for i, bit in enumerate(binary):
            power = len(binary) - i - 1
            power_line += f" 2^{power} "
        lines.append(power_line)
        
        return "\n".join(lines)