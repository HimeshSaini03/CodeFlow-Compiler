"""
DSA (Data Structures & Algorithms) Knowledge Base
20+ core DSA concepts with explanations
"""

from typing import Dict, List, Optional


class DSAKnowledge:
    """Knowledge base for Data Structures and Algorithms concepts"""
    
    CONCEPTS = {
        'array': {
            'name': 'Array',
            'category': 'Data Structures',
            'definition': 'An array is a contiguous block of memory storing elements of the same type. Elements are accessed by index.',
            'properties': {
                'access': 'O(1) - Random access',
                'search': 'O(n) - Linear search',
                'insert': 'O(n) - May shift elements',
                'delete': 'O(n) - May shift elements'
            },
            'example': 'let arr: int[5]; arr[0] = 10; arr[1] = 20;',
            'related': ['List', 'Memory', 'Index'],
            'visualization': '[10][20][30][40][50] ← Contiguous memory'
        },
        
        'sorting': {
            'name': 'Sorting Algorithms',
            'category': 'Algorithms',
            'definition': 'Sorting arranges elements in a specific order (ascending/descending). Multiple algorithms exist with different trade-offs.',
            'algorithms': [
                'Bubble Sort - O(n²) - Simple, stable',
                'Selection Sort - O(n²) - In-place',
                'Insertion Sort - O(n²) - Efficient for small data',
                'Merge Sort - O(n log n) - Stable, divide & conquer',
                'Quick Sort - O(n log n) average - In-place, fast'
            ],
            'example': 'Before: [64, 34, 25, 12] → After: [12, 25, 34, 64]',
            'related': ['Array', 'Comparison', 'Complexity'],
            'use_cases': ['Database queries', 'Search optimization', 'Data analysis']
        },
        
        'bubble_sort': {
            'name': 'Bubble Sort',
            'category': 'Algorithms',
            'definition': 'Bubble Sort repeatedly swaps adjacent elements if they are in wrong order. Largest elements "bubble" to the end.',
            'complexity': {
                'time': 'O(n²) - Worst/Average/Best',
                'space': 'O(1) - In-place'
            },
            'algorithm': '''
for i = 0 to n-1:
    for j = 0 to n-i-1:
        if arr[j] > arr[j+1]:
            swap(arr[j], arr[j+1])
''',
            'example': '[5,1,4,2,8] → [1,5,4,2,8] → [1,4,5,2,8] → ... → [1,2,4,5,8]',
            'related': ['Sorting', 'Swapping', 'Comparison'],
            'pros': ['Simple to understand', 'Stable', 'In-place'],
            'cons': ['Slow for large data', 'Many swaps']
        },
        
        'searching': {
            'name': 'Searching Algorithms',
            'category': 'Algorithms',
            'definition': 'Searching finds the position of a target value in a collection. Different algorithms for different data structures.',
            'algorithms': [
                'Linear Search - O(n) - Works on any array',
                'Binary Search - O(log n) - Requires sorted array',
                'Hash Search - O(1) average - Requires hash table'
            ],
            'example': 'Linear: check each element. Binary: divide and conquer.',
            'related': ['Array', 'Binary Search', 'Linear Search'],
            'comparison': 'Binary is faster but requires sorted data'
        },
        
        'linear_search': {
            'name': 'Linear Search',
            'category': 'Algorithms',
            'definition': 'Linear Search checks each element sequentially until target is found or end is reached.',
            'complexity': {
                'time': 'O(n) - Worst case',
                'space': 'O(1)'
            },
            'algorithm': '''
for i = 0 to n-1:
    if arr[i] == target:
        return i
return -1
''',
            'example': 'Search 25 in [10,20,25,30] → Found at index 2',
            'related': ['Searching', 'Array', 'Iteration'],
            'pros': ['Simple', 'Works on unsorted data', 'No preprocessing'],
            'cons': ['Slow for large arrays', 'O(n) time']
        },
        
        'binary_search': {
            'name': 'Binary Search',
            'category': 'Algorithms',
            'definition': 'Binary Search finds target by repeatedly dividing sorted array in half. Much faster than linear search.',
            'complexity': {
                'time': 'O(log n) - Much faster than linear',
                'space': 'O(1)'
            },
            'requirements': 'Array MUST be sorted',
            'algorithm': '''
left = 0, right = n-1
while left <= right:
    mid = (left + right) / 2
    if arr[mid] == target: return mid
    if arr[mid] < target: left = mid + 1
    else: right = mid - 1
''',
            'example': 'Search 25 in [5,10,15,20,25,30] → mid=2 (15) → mid=4 (25) ✓',
            'related': ['Searching', 'Divide and Conquer', 'Sorted Array'],
            'pros': ['Very fast O(log n)', 'Efficient'],
            'cons': ['Requires sorted array', 'Random access needed']
        },
        
        'recursion': {
            'name': 'Recursion',
            'category': 'Algorithms',
            'definition': 'Recursion is when a function calls itself. Requires base case (termination) and recursive case.',
            'components': [
                'Base Case - Stops recursion',
                'Recursive Case - Calls itself with smaller input'
            ],
            'example': '''
factorial(n):
    if n == 0: return 1      // Base case
    return n * factorial(n-1) // Recursive case
''',
            'related': ['Stack', 'Function Call', 'Base Case'],
            'pros': ['Elegant solutions', 'Natural for tree/graph'],
            'cons': ['Stack overflow risk', 'Memory overhead'],
            'common_examples': ['Factorial', 'Fibonacci', 'Tree Traversal', 'DFS']
        },
        
        'factorial': {
            'name': 'Factorial (Recursive)',
            'category': 'Algorithms',
            'definition': 'Factorial of n (n!) is product of all positive integers ≤ n. Classic recursion example.',
            'formula': 'n! = n × (n-1) × (n-2) × ... × 1',
            'recursive': '''
factorial(n):
    if n == 0: return 1
    return n * factorial(n-1)
''',
            'example': 'factorial(5) = 5×4×3×2×1 = 120',
            'related': ['Recursion', 'Mathematics', 'Base Case'],
            'complexity': 'Time: O(n), Space: O(n) - call stack'
        },
        
        'fibonacci': {
            'name': 'Fibonacci Sequence',
            'category': 'Algorithms',
            'definition': 'Fibonacci: each number is sum of two preceding ones. Classic recursion (and DP) example.',
            'sequence': '0, 1, 1, 2, 3, 5, 8, 13, 21, 34...',
            'recursive': '''
fib(n):
    if n <= 1: return n
    return fib(n-1) + fib(n-2)
''',
            'example': 'fib(6) = 8',
            'related': ['Recursion', 'Dynamic Programming', 'Sequence'],
            'complexity': {
                'recursive': 'O(2^n) - Very slow!',
                'iterative': 'O(n) - Much better',
                'dp': 'O(n) with memoization'
            }
        },
        
        'time_complexity': {
            'name': 'Time Complexity',
            'category': 'Analysis',
            'definition': 'Time complexity measures how runtime grows with input size. Expressed using Big-O notation.',
            'common_notations': [
                'O(1) - Constant (fastest)',
                'O(log n) - Logarithmic (binary search)',
                'O(n) - Linear (single loop)',
                'O(n log n) - Linearithmic (merge sort)',
                'O(n²) - Quadratic (nested loops)',
                'O(2^n) - Exponential (slowest)'
            ],
            'example': 'for loop = O(n), nested for = O(n²)',
            'related': ['Big-O', 'Performance', 'Algorithm Analysis'],
            'importance': 'Helps choose efficient algorithms'
        },
        
        'space_complexity': {
            'name': 'Space Complexity',
            'category': 'Analysis',
            'definition': 'Space complexity measures memory usage growth with input size. Includes variables, data structures, call stack.',
            'components': [
                'Fixed (variables, constants)',
                'Variable (dynamic arrays, recursion stack)'
            ],
            'example': 'Array of n elements = O(n) space',
            'related': ['Memory', 'Time Complexity', 'Optimization'],
            'trade_off': 'Time-Space Tradeoff: faster often needs more memory'
        },
        
        'stack': {
            'name': 'Stack',
            'category': 'Data Structures',
            'definition': 'Stack is LIFO (Last In First Out) structure. Elements added and removed from same end (top).',
            'operations': [
                'push(element) - Add to top',
                'pop() - Remove from top',
                'peek() - View top element',
                'isEmpty() - Check if empty'
            ],
            'example': 'Push: 1,2,3 → Stack: [1,2,3] → Pop → 3 (removed)',
            'related': ['Recursion', 'Function Calls', 'Memory'],
            'applications': ['Function call stack', 'Undo operations', 'Expression evaluation'],
            'complexity': 'All operations O(1)'
        },
        
        'queue': {
            'name': 'Queue',
            'category': 'Data Structures',
            'definition': 'Queue is FIFO (First In First Out) structure. Elements added at rear, removed from front.',
            'operations': [
                'enqueue(element) - Add to rear',
                'dequeue() - Remove from front',
                'peek() - View front element',
                'isEmpty() - Check if empty'
            ],
            'example': 'Enqueue: 1,2,3 → Queue: [1,2,3] → Dequeue → 1 (removed)',
            'related': ['Stack', 'BFS', 'Scheduling'],
            'applications': ['Task scheduling', 'BFS traversal', 'Buffer'],
            'complexity': 'All operations O(1)'
        },
        
        'loop': {
            'name': 'Loop Constructs',
            'category': 'Control Structures',
            'definition': 'Loops repeat code blocks. Main types: for, while, do-while.',
            'types': {
                'for': 'Known iterations: for (i=0; i<n; i=i+1)',
                'while': 'Condition-based: while (condition)',
                'do-while': 'Execute at least once: do { } while (condition)'
            },
            'example': 'for (i=0; i<5; i=i+1) { print(i); } → Prints 0,1,2,3,4',
            'related': ['Iteration', 'Condition', 'Recursion'],
            'complexity': 'Single loop O(n), nested O(n²)'
        },
        
        'condition': {
            'name': 'Conditional Statements',
            'category': 'Control Structures',
            'definition': 'Conditionals execute code based on boolean expressions. Main types: if, if-else, if-else-if.',
            'types': {
                'if': 'Execute if true',
                'if-else': 'Execute one of two branches',
                'if-else-if': 'Multiple conditions',
                'nested': 'Condition inside condition'
            },
            'example': 'if (x > 5) { print("big"); } else { print("small"); }',
            'related': ['Boolean', 'Branch', 'Decision'],
            'complexity': 'O(1) - Single decision point'
        },
        
        'function': {
            'name': 'Function',
            'category': 'Programming Concepts',
            'definition': 'A function is a reusable code block that performs a specific task. Can take parameters and return values.',
            'components': [
                'Name (identifier)',
                'Parameters (inputs)',
                'Body (code)',
                'Return value (output)'
            ],
            'example': '''
function add(a: int, b: int) {
    return a + b;
}
''',
            'related': ['Recursion', 'Scope', 'Parameters'],
            'benefits': ['Reusability', 'Modularity', 'Abstraction', 'Testing']
        },
        
        'variable': {
            'name': 'Variable',
            'category': 'Programming Concepts',
            'definition': 'A variable is a named storage location in memory that holds a value. Has a type and scope.',
            'attributes': [
                'Name (identifier)',
                'Type (int, string, bool)',
                'Value (stored data)',
                'Scope (visibility)',
                'Lifetime (duration)'
            ],
            'example': 'let x: int = 10; // Name: x, Type: int, Value: 10',
            'related': ['Memory', 'Scope', 'Type System'],
            'declaration': 'let name: type = value;'
        },
        
        'iteration': {
            'name': 'Iteration',
            'category': 'Control Structures',
            'definition': 'Iteration is the repetition of a process. Implemented using loops (for, while).',
            'vs_recursion': '''
Iteration: Uses loops, O(1) space
Recursion: Uses function calls, O(n) stack space
''',
            'example': 'for (i=0; i<10; i=i+1) { ... } // 10 iterations',
            'related': ['Loop', 'Recursion', 'Termination'],
            'termination': 'Must have condition that eventually becomes false'
        },
        
        'algorithm': {
            'name': 'Algorithm',
            'category': 'Fundamentals',
            'definition': 'An algorithm is a step-by-step procedure to solve a problem. Must be finite, definite, and effective.',
            'properties': [
                'Input (zero or more)',
                'Output (at least one)',
                'Definiteness (clear steps)',
                'Finiteness (terminates)',
                'Effectiveness (executable)'
            ],
            'example': 'Binary Search Algorithm: 1) Check mid 2) Divide 3) Repeat',
            'related': ['Complexity', 'Efficiency', 'Problem Solving'],
            'analysis': 'Analyze time and space complexity'
        },
        
        'complexity_analysis': {
            'name': 'Complexity Analysis',
            'category': 'Analysis',
            'definition': 'Analyzing algorithms by their resource requirements (time and space) as input size grows.',
            'cases': [
                'Best Case - Minimum time',
                'Average Case - Expected time',
                'Worst Case - Maximum time (most important)'
            ],
            'example': 'Linear Search: Best O(1), Average O(n), Worst O(n)',
            'related': ['Big-O', 'Time Complexity', 'Space Complexity'],
            'importance': 'Predicts performance on large inputs'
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
    
    def search_concepts(self, query: str) -> List[Dict]:
        """Search concepts by query"""
        query_lower = query.lower()
        results = []
        for key, concept in self.concepts.items():
            if query_lower in key or query_lower in concept.get('definition', '').lower():
                results.append(concept)
        return results
    
    def get_concept_count(self) -> int:
        """Get total number of concepts"""
        return len(self.concepts)