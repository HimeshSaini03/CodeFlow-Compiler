"""
Binary Arithmetic Knowledge Base
8+ binary and number system concepts
"""

from typing import Dict, List, Optional


class BinaryKnowledge:
    """Knowledge base for binary arithmetic and number systems"""
    
    CONCEPTS = {
        'binary': {
            'name': 'Binary Number System',
            'category': 'Binary',
            'definition': 'Binary is base-2 number system using only 0 and 1. Computers store all data in binary.',
            'digits': '0, 1 (bits)',
            'place_values': 'Powers of 2: 1, 2, 4, 8, 16, 32, 64, 128...',
            'example': '1010 = 1×8 + 0×4 + 1×2 + 0×1 = 10 (decimal)',
            'related': ['Bit', 'Byte', 'Decimal', 'Hexadecimal'],
            'importance': 'Foundation of all digital computing'
        },
        
        'decimal_to_binary': {
            'name': 'Decimal to Binary Conversion',
            'category': 'Binary',
            'definition': 'Convert decimal (base-10) to binary (base-2) by repeated division by 2.',
            'method': '''
1. Divide number by 2
2. Record remainder (0 or 1)
3. Divide quotient by 2
4. Repeat until quotient is 0
5. Read remainders bottom-to-top
''',
            'example': '''
Convert 10 to binary:

10 ÷ 2 = 5, remainder 0
 5 ÷ 2 = 2, remainder 1
 2 ÷ 2 = 1, remainder 0
 1 ÷ 2 = 0, remainder 1

Read bottom-to-top: 1010
''',
            'related': ['Binary', 'Number Systems', 'Conversion'],
            'formula': 'binary = decimal in base-2'
        },
        
        'binary_to_decimal': {
            'name': 'Binary to Decimal Conversion',
            'category': 'Binary',
            'definition': 'Convert binary to decimal by summing powers of 2 for each 1 bit.',
            'method': '''
1. Write bit positions (right to left): 0, 1, 2, 3...
2. For each 1 bit, calculate 2^position
3. Sum all values
''',
            'example': '''
Convert 1010 to decimal:

Position:  3  2  1  0
Bits:      1  0  1  0

1 × 2^3 = 8
0 × 2^2 = 0
1 × 2^1 = 2
0 × 2^0 = 0
───────────
Total:    10
''',
            'related': ['Binary', 'Decimal', 'Powers of 2'],
            'formula': 'decimal = Σ(bit[i] × 2^i)'
        },
        
        'bit': {
            'name': 'Bit',
            'category': 'Binary',
            'definition': 'A bit (binary digit) is the smallest unit of data. Can be 0 or 1.',
            'values': '0 or 1 (off/on, false/true)',
            'example': 'Binary 1010 has 4 bits',
            'related': ['Byte', 'Binary', 'Boolean'],
            'operations': ['AND', 'OR', 'NOT', 'XOR', 'Shift']
        },
        
        'byte': {
            'name': 'Byte',
            'category': 'Binary',
            'definition': 'A byte is 8 bits. Can represent 256 values (0-255 or -128 to 127).',
            'size': '8 bits = 1 byte',
            'range': '0 to 255 (unsigned) or -128 to 127 (signed)',
            'example': 'Byte: 01001000 = 72 decimal = \'H\' in ASCII',
            'related': ['Bit', 'Memory', 'Character'],
            'multiples': '1 KB = 1024 bytes, 1 MB = 1024 KB'
        },
        
        'hexadecimal': {
            'name': 'Hexadecimal (Base-16)',
            'category': 'Binary',
            'definition': 'Hexadecimal uses 16 digits: 0-9 and A-F. Compact representation of binary.',
            'digits': '0,1,2,3,4,5,6,7,8,9,A,B,C,D,E,F',
            'binary_mapping': '''
0 = 0000    8 = 1000
1 = 0001    9 = 1001
2 = 0010    A = 1010
3 = 0011    B = 1011
4 = 0100    C = 1100
5 = 0101    D = 1101
6 = 0110    E = 1110
7 = 0111    F = 1111
''',
            'example': '0xFF = 255 decimal = 11111111 binary',
            'related': ['Binary', 'Memory Address', 'Color Codes'],
            'use': 'Memory addresses, color codes, debugging'
        },
        
        'bitwise_operations': {
            'name': 'Bitwise Operations',
            'category': 'Binary',
            'definition': 'Operations on individual bits. Used for low-level manipulation.',
            'operations': {
                'AND (&)': '1 if both bits are 1',
                'OR (|)': '1 if either bit is 1',
                'XOR (^)': '1 if bits differ',
                'NOT (~)': 'Invert all bits',
                'Left Shift (<<)': 'Multiply by 2',
                'Right Shift (>>)': 'Divide by 2'
            },
            'example': '''
5 & 3 = 0101 & 0011 = 0001 = 1
5 | 3 = 0101 | 0011 = 0111 = 7
5 ^ 3 = 0101 ^ 0011 = 0110 = 6
''',
            'related': ['Binary', 'Logic', 'Optimization'],
            'applications': ['Flags', 'Masks', 'Encryption', 'Compression']
        },
        
        'twos_complement': {
            'name': "Two's Complement",
            'category': 'Binary',
            'definition': "Method to represent signed integers in binary. Most significant bit indicates sign.",
            'representation': '''
Positive: Normal binary
Negative: Invert bits + 1
''',
            'example': '''
+5 in 8-bit: 00000101
-5 in 8-bit: 11111011 (invert 00000101 → 11111010, +1 → 11111011)
''',
            'related': ['Signed Integers', 'Binary', 'Arithmetic'],
            'range': '8-bit: -128 to 127, 16-bit: -32768 to 32767',
            'advantage': 'Single circuit for addition/subtraction'
        }
    }
    
    def __init__(self):
        self.concepts = self.CONCEPTS
    
    def get_concept(self, name: str) -> Optional[Dict]:
        """Get concept by name"""
        name_lower = name.lower()
        for key, concept in self.concepts.items():
            if name_lower in key or name_lower in concept.get('name', '').lower():
                return concept
        return None
    
    def convert_decimal_to_binary(self, decimal: int) -> str:
        """Convert decimal to binary string"""
        if decimal == 0:
            return "0"
        binary = ""
        n = decimal
        while n > 0:
            binary = str(n % 2) + binary
            n = n // 2
        return binary
    
    def convert_binary_to_decimal(self, binary: str) -> int:
        """Convert binary string to decimal"""
        decimal = 0
        power = 0
        for bit in reversed(binary):
            if bit == '1':
                decimal += 2 ** power
            power += 1
        return decimal
    
    def get_all_concepts(self) -> List[str]:
        """Get list of all concept names"""
        return list(self.concepts.keys())
    
    def get_concept_count(self) -> int:
        """Get total number of concepts"""
        return len(self.concepts)