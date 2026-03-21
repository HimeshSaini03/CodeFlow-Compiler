"""
Memory Management Knowledge Base
10+ memory concepts with detailed explanations
"""

from typing import Dict, List, Optional


class MemoryKnowledge:
    """Knowledge base for memory management concepts"""
    
    CONCEPTS = {
        'memory': {
            'name': 'Memory',
            'category': 'Memory',
            'definition': 'Memory is where programs and data are stored during execution. Organized as addresses (locations) that store values.',
            'types': [
                'RAM (Random Access Memory) - Volatile, fast',
                'ROM (Read Only Memory) - Non-volatile',
                'Cache - Very fast, small',
                'Virtual Memory - Disk as extension of RAM'
            ],
            'organization': 'Linear addresses: 0x0000, 0x0004, 0x0008, ...',
            'example': 'Variable x at 0x1000 stores value 10',
            'related': ['Stack', 'Heap', 'Address', 'Variable']
        },
        
        'stack': {
            'name': 'Stack Memory',
            'category': 'Memory',
            'definition': 'Stack is a region of memory for local variables and function calls. Grows and shrinks automatically (LIFO).',
            'characteristics': [
                'Automatic allocation/deallocation',
                'Fast access',
                'Limited size',
                'LIFO (Last In First Out)'
            ],
            'stores': [
                'Local variables',
                'Function parameters',
                'Return addresses',
                'Call stack frames'
            ],
            'example': '''
function main() {
    let x: int = 10;  // Stored on stack
    let y: int = 20;  // Stored on stack above x
}
// x and y automatically removed when function ends
''',
            'related': ['Heap', 'Function Call', 'Scope'],
            'layout': '''
High Address
┌─────────────┐
│   Stack     │ ← Grows down
│   (locals)  │
├─────────────┤
│   Heap      │ ← Grows up
└─────────────┘
Low Address
'''
        },
        
        'heap': {
            'name': 'Heap Memory',
            'category': 'Memory',
            'definition': 'Heap is a region for dynamic memory allocation. Manually managed (allocate/free). Larger than stack.',
            'characteristics': [
                'Manual allocation/deallocation',
                'Slower than stack',
                'Large size',
                'No automatic cleanup'
            ],
            'stores': [
                'Dynamic arrays',
                'Objects',
                'Large data structures'
            ],
            'example': 'In C: malloc(), free() | In CodeFlow: (managed automatically)',
            'related': ['Stack', 'Dynamic Allocation', 'Memory Leak'],
            'issues': ['Memory leaks', 'Fragmentation', 'Dangling pointers']
        },
        
        'address': {
            'name': 'Memory Address',
            'category': 'Memory',
            'definition': 'A memory address is a unique identifier for a memory location. Represented in hexadecimal (0x1000).',
            'size': 'Typically 4 bytes (32-bit) or 8 bytes (64-bit)',
            'format': 'Hexadecimal: 0x0000, 0x0004, 0x1000, 0xFFFF',
            'example': '''
Variable x at address 0x1000
Variable y at address 0x1004 (4 bytes later for int)
''',
            'related': ['Pointer', 'Reference', 'Memory Layout'],
            'operations': ['Read from address', 'Write to address']
        },
        
        'variable_allocation': {
            'name': 'Variable Allocation',
            'category': 'Memory',
            'definition': 'When a variable is declared, memory is allocated based on its type. Size depends on type.',
            'sizes': {
                'int': '4 bytes (32 bits)',
                'bool': '1 byte (8 bits)',
                'string': 'Variable (pointer + characters)',
                'array[n]': 'n × element_size bytes'
            },
            'example': '''
let x: int = 10;     // Allocates 4 bytes at 0x1000
let y: int = 20;     // Allocates 4 bytes at 0x1004
let arr: int[5];     // Allocates 20 bytes at 0x1008
''',
            'related': ['Stack', 'Type System', 'Memory Layout'],
            'lifetime': 'From declaration to end of scope'
        },
        
        'scope': {
            'name': 'Scope & Lifetime',
            'category': 'Memory',
            'definition': 'Scope is where a variable is accessible. Lifetime is how long it exists in memory.',
            'scope_types': {
                'Global': 'Entire program, lifetime = program duration',
                'Local': 'Inside function, lifetime = function execution',
                'Block': 'Inside { }, lifetime = block execution'
            },
            'example': '''
let x: int = 10;        // Global scope

function main() {
    let y: int = 20;    // Local to main
    {
        let z: int = 30; // Block scope
    }
    // z is out of scope here
}
// y is out of scope here
''',
            'related': ['Stack', 'Memory', 'Variable'],
            'rules': 'Inner scope can access outer, not vice versa'
        },
        
        'memory_layout': {
            'name': 'Memory Layout',
            'category': 'Memory',
            'definition': 'Memory layout shows how variables are arranged in memory. Contiguous for arrays, sequential for locals.',
            'example': '''
Code:
let x: int = 10;
let y: int = 20;
let arr: int[3];

Memory:
┌──────────┬──────────┬──────────┬──────────┬──────────┬──────────┐
│  0x1000  │  0x1004  │  0x1008  │  0x100C  │  0x1010  │  0x1014  │
├──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
│  x = 10  │  y = 20  │ arr[0]=? │ arr[1]=? │ arr[2]=? │          │
└──────────┴──────────┴──────────┴──────────┴──────────┴──────────┘
''',
            'related': ['Address', 'Array', 'Variable Allocation'],
            'alignment': 'Variables aligned to word boundaries (4 bytes)'
        },
        
        'array_memory': {
            'name': 'Array Memory Layout',
            'category': 'Memory',
            'definition': 'Arrays store elements in contiguous memory. Element i is at base_address + (i × element_size).',
            'formula': 'address[i] = base_address + (i × sizeof(element))',
            'example': '''
let arr: int[5];  // Base: 0x1000

arr[0] at 0x1000 (0x1000 + 0×4)
arr[1] at 0x1004 (0x1000 + 1×4)
arr[2] at 0x1008 (0x1000 + 2×4)
arr[3] at 0x100C (0x1000 + 3×4)
arr[4] at 0x1010 (0x1000 + 4×4)
''',
            'related': ['Array', 'Address', 'Memory Layout'],
            'access': 'O(1) - Direct calculation'
        },
        
        'call_stack': {
            'name': 'Call Stack',
            'category': 'Memory',
            'definition': 'Call stack tracks active function calls. Each call creates a stack frame with parameters, locals, and return address.',
            'stack_frame': {
                'Return Address': 'Where to return after function',
                'Parameters': 'Function arguments',
                'Local Variables': 'Function locals',
                'Saved Registers': 'Preserved register values'
            },
            'example': '''
main() calls add(5, 3):

Stack (top to bottom):
┌─────────────────────┐
│ add() frame         │
│  params: 5, 3       │
│  locals: result     │
│  return: to main    │
├─────────────────────┤
│ main() frame        │
│  locals: x, y       │
│  return: to OS      │
└─────────────────────┘
''',
            'related': ['Stack', 'Function', 'Recursion'],
            'overflow': 'Too many recursive calls = stack overflow'
        },
        
        'memory_access': {
            'name': 'Memory Access',
            'category': 'Memory',
            'definition': 'Memory access is reading from or writing to memory locations. Different operations have different costs.',
            'operations': {
                'Read': 'Load value from address',
                'Write': 'Store value to address',
                'Allocate': 'Reserve memory region',
                'Deallocate': 'Release memory region'
            },
            'costs': {
                'Register': '~1 cycle (fastest)',
                'Cache': '~10 cycles',
                'RAM': '~100 cycles',
                'Disk': '~10,000,000 cycles (slowest)'
            },
            'example': 'x = 10 (write), y = x (read x, write y)',
            'related': ['Cache', 'Performance', 'Address'],
            'optimization': 'Access memory sequentially when possible'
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