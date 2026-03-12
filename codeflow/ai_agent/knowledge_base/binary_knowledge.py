"""
Binary Arithmetic Knowledge
Rules for binary conversion and operations
"""

from typing import Dict, List


class BinaryKnowledge:
    """Knowledge base for binary number system"""
    
    def decimal_to_binary(self, decimal: int) -> str:
        """Convert decimal to binary string"""
        if decimal == 0:
            return "0"
        
        binary = ""
        n = decimal
        while n > 0:
            binary = str(n % 2) + binary
            n = n // 2
        
        return binary
    
    def binary_to_decimal(self, binary: str) -> int:
        """Convert binary string to decimal"""
        decimal = 0
        power = 0
        
        for bit in reversed(binary):
            if bit == '1':
                decimal += 2 ** power
            power += 1
        
        return decimal
    
    def get_binary_breakdown(self, decimal: int) -> List[Dict]:
        """Get detailed breakdown of binary conversion"""
        binary = self.decimal_to_binary(decimal)
        breakdown = []
        
        for i, bit in enumerate(reversed(binary)):
            breakdown.append({
                'position': i,
                'bit': bit,
                'value': int(bit) * (2 ** i),
                'formula': f"{bit} × 2^{i} = {int(bit) * (2 ** i)}"
            })
        
        return breakdown
    
    def get_operation_visualization(self, op: str, a: int, b: int) -> Dict:
        """Get visualization data for binary operation"""
        if op == '+':
            result = a + b
        elif op == '-':
            result = a - b
        elif op == '*':
            result = a * b
        else:
            return {'error': 'Unsupported operation'}
        
        return {
            'operation': op,
            'operand_a': {
                'decimal': a,
                'binary': self.decimal_to_binary(a)
            },
            'operand_b': {
                'decimal': b,
                'binary': self.decimal_to_binary(b)
            },
            'result': {
                'decimal': result,
                'binary': self.decimal_to_binary(result)
            }
        }