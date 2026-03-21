"""
Computer Organization & Architecture Knowledge Base
10+ COA concepts
"""

from typing import Dict, List, Optional


class COAKnowledge:
    """Knowledge base for Computer Organization & Architecture"""
    
    CONCEPTS = {
        'cpu': {
            'name': 'CPU (Central Processing Unit)',
            'category': 'COA',
            'definition': 'The CPU is the brain of the computer. Executes instructions and processes data.',
            'components': [
                'ALU (Arithmetic Logic Unit) - Math/logic operations',
                'Control Unit - Directs operations',
                'Registers - Fast storage',
                'Cache - Fast memory'
            ],
            'functions': ['Fetch', 'Decode', 'Execute', 'Store'],
            'example': 'ADD instruction: CPU reads operands, adds them, stores result',
            'related': ['ALU', 'Registers', 'Instruction Cycle'],
            'performance': 'Clock speed (GHz), cores, cache size'
        },
        
        'alu': {
            'name': 'ALU (Arithmetic Logic Unit)',
            'category': 'COA',
            'definition': 'ALU performs arithmetic (add, subtract) and logic (AND, OR, NOT) operations.',
            'operations': {
                'Arithmetic': 'ADD, SUBTRACT, MULTIPLY, DIVIDE',
                'Logic': 'AND, OR, NOT, XOR',
                'Shift': 'Left shift, Right shift',
                'Compare': 'Equal, Greater than, Less than'
            },
            'example': 'ADD: Input A=5, B=3 → Output=8',
            'related': ['CPU', 'Registers', 'Binary'],
            'inputs': 'Operands from registers',
            'outputs': 'Result to register, status flags'
        },
        
        'registers': {
            'name': 'Registers',
            'category': 'COA',
            'definition': 'Registers are small, fast storage locations inside CPU. Hold data being processed.',
            'types': {
                'Accumulator (ACC)': 'Stores operation results',
                'Program Counter (PC)': 'Next instruction address',
                'Instruction Register (IR)': 'Current instruction',
                'Memory Address Register (MAR)': 'Memory address',
                'Memory Data Register (MDR)': 'Memory data',
                'General Purpose': 'Temporary storage'
            },
            'example': 'R1 = 10, R2 = 20, R3 = R1 + R2 = 30',
            'related': ['CPU', 'Memory', 'ALU'],
            'speed': 'Fastest storage (1 CPU cycle)',
            'size': 'Typically 32 or 64 bits'
        },
        
        'instruction_cycle': {
            'name': 'Instruction Cycle',
            'category': 'COA',
            'definition': 'The instruction cycle is the sequence of steps CPU follows to execute each instruction.',
            'phases': [
                '1. Fetch - Get instruction from memory',
                '2. Decode - Interpret instruction',
                '3. Execute - Perform operation',
                '4. Store - Write result back'
            ],
            'example': '''
ADD R1, R2:
Fetch: Get ADD instruction
Decode: Recognize ADD operation
Execute: Add R1 + R2
Store: Save result to destination
''',
            'related': ['CPU', 'Memory', 'Control Unit'],
            'time': 'Multiple clock cycles per instruction'
        },
        
        'memory_hierarchy': {
            'name': 'Memory Hierarchy',
            'category': 'COA',
            'definition': 'Memory hierarchy organizes storage by speed and size. Faster = smaller + expensive.',
            'levels': '''
┌─────────────────┐
│    Registers    │ ← Fastest, smallest
├─────────────────┤
│     Cache       │
├─────────────────┤
│      RAM        │
├─────────────────┤
│   Hard Drive    │ ← Slowest, largest
└─────────────────┘
''',
            'trade_off': 'Speed vs Size vs Cost',
            'related': ['Cache', 'RAM', 'Storage'],
            'principle': 'Locality of Reference (access nearby data)'
        },
        
        'cache': {
            'name': 'Cache Memory',
            'category': 'COA',
            'definition': 'Cache is small, fast memory between CPU and RAM. Stores frequently accessed data.',
            'levels': {
                'L1 Cache': 'Smallest, fastest, in CPU',
                'L2 Cache': 'Larger, slightly slower',
                'L3 Cache': 'Largest, shared between cores'
            },
            'example': 'Loop data kept in cache for fast access',
            'related': ['Memory Hierarchy', 'RAM', 'CPU'],
            'hit_rate': 'Percentage of requests found in cache',
            'benefit': 'Reduces average memory access time'
        },
        
        'machine_code': {
            'name': 'Machine Code',
            'category': 'COA',
            'definition': 'Machine code is binary instructions that CPU executes directly. Lowest level of programming.',
            'format': 'Opcode + Operands (binary)',
            'example': '10110000 01100001 = MOV AL, 97 (x86)',
            'related': ['Assembly', 'Instruction Set', 'CPU'],
            'characteristics': ['CPU-specific', 'Binary', 'Not human-readable'],
            'execution': 'Directly executed by CPU'
        },
        
        'assembly': {
            'name': 'Assembly Language',
            'category': 'COA',
            'definition': 'Assembly is low-level language using mnemonics for machine instructions. One-to-one with machine code.',
            'example': '''
MOV AX, 5      ; Load 5 into AX
ADD AX, 3      ; Add 3 to AX
MOV BX, AX     ; Copy AX to BX
''',
            'related': ['Machine Code', 'Assembler', 'CPU'],
            'advantages': ['Fast', 'Direct hardware control', 'Efficient'],
            'disadvantages': ['CPU-specific', 'Hard to read', 'Not portable']
        },
        
        'bus': {
            'name': 'System Bus',
            'category': 'COA',
            'definition': 'Bus is communication pathway between CPU, memory, and I/O. Transfers data, addresses, control signals.',
            'types': {
                'Data Bus': 'Carries data (bidirectional)',
                'Address Bus': 'Carries memory addresses (unidirectional)',
                'Control Bus': 'Carries control signals'
            },
            'example': '32-bit data bus transfers 4 bytes at a time',
            'related': ['CPU', 'Memory', 'I/O'],
            'bandwidth': 'Bus width × clock speed',
            'bottleneck': 'Often limits system performance'
        },
        
        'io': {
            'name': 'Input/Output (I/O)',
            'category': 'COA',
            'definition': 'I/O allows CPU to communicate with external devices (keyboard, display, disk).',
            'methods': {
                'Programmed I/O': 'CPU directly controls I/O',
                'Interrupt-driven': 'Device signals CPU when ready',
                'DMA': 'Direct Memory Access (bypasses CPU)'
            },
            'example': 'Keyboard input → Interrupt → CPU reads key',
            'related': ['Interrupt', 'DMA', 'Device Controller'],
            'devices': ['Keyboard', 'Mouse', 'Display', 'Disk', 'Network']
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
    
    def get_all_concepts(self) -> List[str]:
        """Get list of all concept names"""
        return list(self.concepts.keys())
    
    def get_concept_count(self) -> int:
        """Get total number of concepts"""
        return len(self.concepts)