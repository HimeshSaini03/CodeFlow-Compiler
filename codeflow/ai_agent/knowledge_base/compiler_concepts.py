"""
Compiler Design Knowledge Base
15+ core compiler concepts with detailed explanations
"""

from typing import Dict, List, Optional


class CompilerKnowledge:
    """
    Knowledge base for compiler design concepts.
    Contains definitions, examples, and related concepts.
    """
    
    CONCEPTS = {
        'compiler': {
            'name': 'Compiler',
            'category': 'Compiler Design',
            'definition': '''A compiler is a program that translates source code written in a high-level programming language into a lower-level language (assembly, machine code, or another high-level language) that can be executed by a computer.''',
            'stages': [
                'Lexical Analysis (Lexer)',
                'Syntax Analysis (Parser)',
                'Semantic Analysis',
                'Intermediate Code Generation',
                'Code Optimization',
                'Code Generation'
            ],
            'example': 'CodeFlow Compiler: CodeFlow (.cf) → C Code → Executable',
            'related': ['Interpreter', 'Assembler', 'Linker', 'Loader'],
            'diagram': '''
Source Code → [Lexer] → Tokens → [Parser] → AST → [Semantic] → 
              [CodeGen] → Target Code → [Optimizer] → Optimized Code
'''
        },
        
        'lexer': {
            'name': 'Lexer (Lexical Analyzer)',
            'category': 'Compiler Design',
            'definition': '''The Lexer is the first phase of a compiler. It reads the source code character by character and groups them into meaningful sequences called tokens. It removes whitespace and comments.''',
            'input': 'Source code characters',
            'output': 'Stream of tokens',
            'example': '''
Input:  let x: int = 10;
Output: [LET] [IDENT:x] [COLON] [INT] [EQUAL] [NUMBER:10] [SEMICOLON]
''',
            'related': ['Token', 'Pattern', 'Regular Expression', 'Scanner'],
            'common_errors': [
                'Invalid character',
                'Unterminated string',
                'Unknown token'
            ]
        },
        
        'token': {
            'name': 'Token',
            'category': 'Compiler Design',
            'definition': '''A token is the smallest unit of meaning in source code. Each token has a type (keyword, identifier, operator, etc.) and a value. Tokens are produced by the lexer.''',
            'token_types': [
                'Keywords (let, if, while, function, return)',
                'Identifiers (variable names, function names)',
                'Literals (numbers, strings)',
                'Operators (+, -, *, /, =, ==, <, >)',
                'Delimiters ((), {}, [], ;, ,)'
            ],
            'example': '''
Code: x = 10 + y;
Tokens: 
  [IDENT:x] [EQUAL] [NUMBER:10] [PLUS] [IDENT:y] [SEMICOLON]
''',
            'related': ['Lexer', 'Parser', 'Symbol Table'],
            'structure': {
                'type': 'Token category (e.g., IDENT, NUMBER)',
                'value': 'Actual text/value',
                'line': 'Line number in source',
                'column': 'Column position'
            }
        },
        
        'parser': {
            'name': 'Parser (Syntax Analyzer)',
            'category': 'Compiler Design',
            'definition': '''The Parser is the second phase of a compiler. It takes tokens from the lexer and arranges them into a hierarchical structure called a parse tree or abstract syntax tree (AST). It checks if the code follows the grammar rules.''',
            'input': 'Stream of tokens',
            'output': 'Abstract Syntax Tree (AST)',
            'example': '''
Tokens: [LET] [IDENT:x] [COLON] [INT] [EQUAL] [NUMBER:10]
AST: VarDeclNode
       ├─ name: x
       ├─ type: int
       └─ value: 10
''',
            'related': ['AST', 'Grammar', 'BNF', 'Parse Tree'],
            'parsing_techniques': [
                'Top-Down Parsing (Recursive Descent)',
                'Bottom-Up Parsing (LR, LALR)',
                'Predictive Parsing'
            ],
            'common_errors': [
                'Syntax error',
                'Missing semicolon',
                'Unexpected token',
                'Mismatched brackets'
            ]
        },
        
        'ast': {
            'name': 'AST (Abstract Syntax Tree)',
            'category': 'Compiler Design',
            'definition': '''An AST is a tree representation of the syntactic structure of source code. Each node represents a construct occurring in the code. It abstracts away unnecessary details like parentheses and semicolons.''',
            'purpose': 'Intermediate representation for semantic analysis and code generation',
            'example': '''
Code: function main() { let x: int = 10; return x; }

AST:
ProgramNode
└─ FunctionNode(name=main)
   ├─ params: []
   ├─ return_type: int
   └─ body: BlockNode
      ├─ VarDeclNode(name=x, type=int, value=10)
      └─ ReturnNode(value=x)
''',
            'related': ['Parser', 'Syntax Tree', 'Intermediate Representation'],
            'node_types': [
                'ProgramNode (root)',
                'FunctionNode',
                'BlockNode',
                'VarDeclNode',
                'AssignNode',
                'IfNode',
                'WhileNode',
                'PrintNode',
                'ReturnNode',
                'BinaryOpNode',
                'LiteralNode',
                'VariableNode'
            ]
        },
        
        'semantic_analysis': {
            'name': 'Semantic Analysis',
            'category': 'Compiler Design',
            'definition': '''Semantic Analysis is the third phase of compilation. It checks if the code makes sense semantically (type checking, variable declaration, scope resolution). It ensures the code follows language rules beyond syntax.''',
            'checks': [
                'Type checking (int + string = error)',
                'Variable declaration before use',
                'Function signature matching',
                'Scope resolution',
                'Return type validation'
            ],
            'example': '''
Error: let x: int = "hello";
Reason: Cannot assign string to int variable

Error: print(y);
Reason: Variable 'y' not declared
''',
            'related': ['Symbol Table', 'Type System', 'Scope'],
            'outputs': [
                'Annotated AST',
                'Symbol Table',
                'Type Information'
            ]
        },
        
        'symbol_table': {
            'name': 'Symbol Table',
            'category': 'Compiler Design',
            'definition': '''A symbol table is a data structure maintained by the compiler to track identifiers (variables, functions) and their attributes (type, scope, memory location). It's built during semantic analysis.''',
            'attributes': [
                'Name (identifier)',
                'Type (int, string, bool)',
                'Scope (global, local, function)',
                'Memory address/offset',
                'Size (bytes)'
            ],
            'example': '''
Symbol Table:
┌──────────┬─────────┬────────┬────────────┐
│   Name   │  Type   │ Scope  │  Address   │
├──────────┼─────────┼────────┼────────────┤
│   main   │ function│ global │   0x0000   │
│   x      │   int   │ local  │   0x1000   │
│   y      │   int   │ local  │   0x1004   │
└──────────┴─────────┴────────┴────────────┘
''',
            'related': ['Scope', 'Semantic Analysis', 'Memory Layout'],
            'operations': [
                'insert(name, attributes)',
                'lookup(name)',
                'enter_scope()',
                'exit_scope()'
            ]
        },
        
        'codegen': {
            'name': 'Code Generation',
            'category': 'Compiler Design',
            'definition': '''Code Generation is the phase where the compiler translates the AST (or intermediate representation) into target code (C, assembly, machine code). This is the final major phase of compilation.''',
            'input': 'Annotated AST',
            'output': 'Target language code',
            'example': '''
CodeFlow: let x: int = 10;
C Code:   int x = 10;

CodeFlow: print(x);
C Code:   printf("%d", x);
''',
            'related': ['Intermediate Representation', 'Target Machine', 'Assembly'],
            'considerations': [
                'Register allocation',
                'Instruction selection',
                'Memory management',
                'Calling conventions'
            ]
        },
        
        'intermediate_code': {
            'name': 'Intermediate Representation (IR)',
            'category': 'Compiler Design',
            'definition': '''IR is an intermediate form of the program between source code and target code. It's independent of both source language and target machine, enabling optimizations.''',
            'types': [
                'Three-Address Code',
                'Abstract Syntax Tree',
                'Control Flow Graph',
                'Static Single Assignment (SSA)'
            ],
            'example': '''
Three-Address Code:
  t1 = 10
  x = t1
  t2 = x + 5
  y = t2
''',
            'related': ['Optimization', 'Code Generation', 'AST'],
            'benefits': [
                'Machine independent',
                'Enables optimizations',
                'Easier to analyze',
                'Reusable for multiple targets'
            ]
        },
        
        'optimization': {
            'name': 'Code Optimization',
            'category': 'Compiler Design',
            'definition': '''Optimization improves the intermediate or target code to make it faster, smaller, or more efficient without changing its meaning. Can be done at various compilation stages.''',
            'types': [
                'Constant Folding (3 + 4 → 7)',
                'Dead Code Elimination',
                'Loop Optimization',
                'Inline Expansion',
                'Common Subexpression Elimination'
            ],
            'example': '''
Before: x = 3 + 4;
After:  x = 7;

Before: if (false) { print(x); }
After:  (removed - dead code)
''',
            'related': ['Intermediate Code', 'Performance', 'Compiler Backend'],
            'goals': [
                'Reduce execution time',
                'Reduce code size',
                'Reduce memory usage',
                'Reduce power consumption'
            ]
        },
        
        'grammar': {
            'name': 'Grammar (BNF/EBNF)',
            'category': 'Compiler Design',
            'definition': '''A formal grammar defines the syntax of a programming language using production rules. BNF (Backus-Naur Form) and EBNF (Extended BNF) are common notation systems.''',
            'example': '''
EBNF for CodeFlow:

function    → 'function' IDENT '(' params? ')' type? block
params      → param (',' param)*
param       → IDENT ':' type
block       → '{' statement* '}'
statement   → var_decl | assign | if | while | print | return
var_decl    → 'let' IDENT ':' type '=' expression ';'
''',
            'related': ['Parser', 'Syntax', 'Production Rules'],
            'components': [
                'Terminals (tokens)',
                'Non-terminals (syntactic variables)',
                'Production rules',
                'Start symbol'
            ]
        },
        
        'scope': {
            'name': 'Scope',
            'category': 'Compiler Design',
            'definition': '''Scope defines the region of code where a variable or identifier is accessible. Common scopes include global, function/local, and block scope.''',
            'types': [
                'Global Scope (entire program)',
                'Function Scope (inside function)',
                'Block Scope (inside { })',
                'Local Scope (current block)'
            ],
            'example': '''
let x: int = 10;        // Global scope

function main() {
    let y: int = 20;    // Local to main
    if (true) {
        let z: int = 30; // Block scope
    }
    // z is not accessible here
}
// y is not accessible here
''',
            'related': ['Symbol Table', 'Lifetime', 'Visibility'],
            'rules': [
                'Inner scope can access outer scope',
                'Outer scope cannot access inner scope',
                'Same name in inner scope shadows outer'
            ]
        },
        
        'type_system': {
            'name': 'Type System',
            'category': 'Compiler Design',
            'definition': '''A type system defines how variables are classified into types (int, string, bool) and what operations are valid on each type. It prevents type errors at compile time.''',
            'type_categories': [
                'Primitive (int, bool, string)',
                'Composite (array, struct)',
                'Function types'
            ],
            'example': '''
Valid:   let x: int = 10;
         let y: int = x + 5;

Invalid: let x: int = "hello";  // Type mismatch
         let y: int = x + "5";  // Cannot add int + string
''',
            'related': ['Semantic Analysis', 'Type Checking', 'Type Inference'],
            'checking_types': [
                'Static (compile-time)',
                'Dynamic (runtime)',
                'Strong (strict)',
                'Weak (lenient)'
            ]
        },
        
        'error_handling': {
            'name': 'Error Handling',
            'category': 'Compiler Design',
            'definition': '''Error handling in compilers detects, reports, and sometimes recovers from errors during compilation. Errors can occur at any compilation stage.''',
            'error_types': [
                'Lexical Errors (invalid characters)',
                'Syntax Errors (grammar violations)',
                'Semantic Errors (type mismatches)',
                'Runtime Errors (division by zero)'
            ],
            'example': '''
Lexical:   let @x = 10;      // Invalid character @
Syntax:    let x int = 10;   // Missing colon
Semantic:  let x: int = "hi"; // Type mismatch
''',
            'related': ['Error Messages', 'Recovery', 'Debugging'],
            'recovery_strategies': [
                'Panic Mode (skip to next statement)',
                'Phrase Level (fix locally)',
                'Error Productions (grammar rules for errors)',
                'Global Correction (find minimal fix)'
            ]
        },
        
        'compiler_phases': {
            'name': 'Compiler Phases',
            'category': 'Compiler Design',
            'definition': '''A compiler works in distinct phases, each transforming the program representation. Understanding phases helps debug and optimize compilation.''',
            'phases': [
                '1. Lexical Analysis → Tokens',
                '2. Syntax Analysis → AST',
                '3. Semantic Analysis → Annotated AST',
                '4. Intermediate Code → IR',
                '5. Optimization → Optimized IR',
                '6. Code Generation → Target Code',
                '7. Linking → Executable'
            ],
            'diagram': '''
┌─────────────────────────────────────────────────────────────┐
│  SOURCE → [LEXER] → [PARSER] → [SEMANTIC] → [CODEGEN] → OUT │
│            Tokens     AST        Checked      Target         │
└─────────────────────────────────────────────────────────────┘
            Symbol Table & Error Handler (throughout)
''',
            'related': ['Pipeline', 'Frontend', 'Backend', 'Middle-end']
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
            if (query_lower in key or 
                query_lower in concept.get('name', '').lower() or
                query_lower in concept.get('definition', '').lower()):
                results.append(concept)
        
        return results
    
    def get_concept_count(self) -> int:
        """Get total number of concepts"""
        return len(self.concepts)
    
    def get_category_concepts(self, category: str) -> List[Dict]:
        """Get all concepts in a category"""
        results = []
        for concept in self.concepts.values():
            if concept.get('category', '').lower() == category.lower():
                results.append(concept)
        return results