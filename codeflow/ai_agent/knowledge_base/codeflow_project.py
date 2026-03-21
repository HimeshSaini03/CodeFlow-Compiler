"""
CodeFlow Project Knowledge Base
Everything about the CodeFlow compiler project
"""

from typing import Dict, List, Optional


class CodeFlowProjectKnowledge:
    """
    Comprehensive knowledge about CodeFlow compiler project
    Architecture, components, technologies, design decisions
    """
    
    PROJECT_INFO = {
        'name': 'CodeFlow',
        'version': '2.0.0',
        'type': 'Educational Compiler Framework',
        'language': 'Python 3.10+',
        'gui': 'Tkinter (Python GUI toolkit)',
        'target': 'C Language (CodeFlow → C → Executable)',
        
        'description': '''
CodeFlow is an educational compiler that translates CodeFlow language 
(simplified C-like syntax) into C code, which is then compiled to 
executable using GCC. It features AI-powered visualizations, interactive 
chat assistance, and real-time execution animations to help students 
understand compiler design concepts.
''',
        
        'key_features': [
            'Complete compilation pipeline (Lexer → Parser → Semantic → CodeGen)',
            'AI Visual Agent with 70+ CS concepts knowledge base',
            'Interactive chat interface for code explanations',
            'Real-time execution flow animation',
            'Compilation lifecycle visualization',
            'Binary conversion and memory layout display',
            'Error detection with helpful explanations',
            'Support for variables, arrays, loops, conditions, functions'
        ],
        
        'architecture': '''
┌─────────────────────────────────────────────────────────────────┐
│                    CODEFLOW COMPILER                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  FRONTEND (Python)                                              │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐             │
│  │   Lexer     │→ │   Parser    │→ │  Semantic   │             │
│  │  (Tokens)   │  │    (AST)    │  │  Analysis   │             │
│  └─────────────┘  └─────────────┘  └─────────────┘             │
│                          │                                      │
│                          ▼                                      │
│                    ┌─────────────┐                              │
│  MIDDLE-END        │     AST     │                              │
│                    └─────────────┘                              │
│                          │                                      │
│                          ▼                                      │
│  BACKEND           ┌─────────────┐                              │
│                    │  CodeGen    │                              │
│                    │   (C Code)  │                              │
│                    └─────────────┘                              │
│                          │                                      │
│                          ▼                                      │
│  EXTERNAL            GCC Compiler                               │
│                    (C → Executable)                             │
│                                                                 │
│  VISUALIZATION & AI                                             │
│  • Binary/Memory Display                                        │
│  • Execution Animation                                          │
│  • Lifecycle Diagram                                            │
│  • Chat Assistant (70+ concepts)                                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
''',
        
        'components': {
            'Lexer': {
                'file': 'compiler/lexer.py',
                'purpose': 'Tokenizes source code into tokens',
                'output': 'List of Token objects',
                'handles': 'Keywords, identifiers, numbers, operators, delimiters'
            },
            'Parser': {
                'file': 'compiler/parser.py',
                'purpose': 'Builds Abstract Syntax Tree (AST) from tokens',
                'output': 'AST (tree of nodes)',
                'handles': 'Syntax validation, grammar rules'
            },
            'Semantic Analysis': {
                'file': 'compiler/semantic.py',
                'purpose': 'Type checking, symbol table management',
                'output': 'Annotated AST',
                'handles': 'Type validation, scope resolution'
            },
            'Code Generator': {
                'file': 'compiler/codegen.py',
                'purpose': 'Generates C code from AST',
                'output': 'C source code',
                'handles': 'Code translation, C syntax generation'
            },
            'AI Agent': {
                'files': 'ai_agent/',
                'purpose': 'Provides intelligent explanations and visualizations',
                'features': 'Chat, Binary conversion, Memory layout, Execution trace',
                'knowledge': '70+ concepts (Compiler, DSA, Memory, Binary, COA, OS)'
            },
            'GUI': {
                'files': 'gui/',
                'purpose': 'User interface using Tkinter',
                'components': 'Editor, Output tabs, Animation panel, Lifecycle view'
            }
        },
        
        'file_structure': '''
codeflow/
├── compiler/              # Core compiler modules
│   ├── lexer.py          # Tokenizer
│   ├── parser.py         # AST builder
│   ├── ast_nodes.py      # AST node definitions
│   ├── semantic.py       # Type checking
│   ├── codegen.py        # C code generation
│   └── compiler.py       # Main compiler orchestrator
│
├── ai_agent/             # AI-powered features
│   ├── agent_core.py     # Main AI agent
│   ├── chat/             # Chat interface
│   ├── knowledge_base/   # 70+ CS concepts
│   └── visualization/    # Animations & diagrams
│
├── gui/                  # Graphical user interface
│   ├── main_window.py    # Main application window
│   ├── editor.py         # Code editor
│   ├── analysis_view.py  # Output tabs
│   ├── ai_agent_panel.py # AI Agent panel
│   ├── animation_panel.py# Execution animation
│   └── lifecycle_panel.py# Lifecycle diagram
│
├── examples/             # Test programs
├── output/               # Generated C code & executables
└── main.py               # Application entry point
''',
        
        'technologies': {
            'Language': 'Python 3.10+',
            'GUI Framework': 'Tkinter (built-in Python GUI)',
            'Compiler Backend': 'GCC (GNU Compiler Collection)',
            'Target Language': 'C',
            'Architecture': 'Source-to-Source Compiler',
            'AI Approach': 'Rule-based (NO external ML APIs)',
            'Knowledge Base': '70+ CS concepts with templates'
        },
        
        'how_it_works': '''
1. User writes CodeFlow code in editor
2. Click "Compile" button
3. Lexer breaks code into tokens
4. Parser builds AST from tokens
5. Semantic analysis validates types
6. CodeGen generates C code
7. GCC compiles C to executable
8. AI Agent analyzes and visualizes
9. User can ask questions via chat
10. Animations show execution flow
''',
        
        'design_decisions': {
            'Why Python?': 'Fast development, excellent for educational tools',
            'Why Tkinter?': 'Built-in, no external dependencies, cross-platform',
            'Why C target?': 'Familiar to students, GCC is reliable and portable',
            'Why rule-based AI?': 'Deterministic, explainable, no API costs',
            'Why visualizations?': 'Helps students understand abstract concepts',
            'Why chat interface?': 'Interactive learning, immediate feedback'
        },
        
        'supported_features': {
            'Data Types': ['int', 'bool', 'string', 'arrays'],
            'Control Flow': ['if', 'if-else', 'while', 'for'],
            'Functions': ['Function declaration', 'Parameters', 'Return values'],
            'Operators': ['Arithmetic (+, -, *, /)', 'Comparison (==, !=, <, >)', 'Boolean (&&, ||, !)', 'Assignment (=)'],
            'Variables': ['Declaration', 'Assignment', 'Scope (local/global)'],
            'Arrays': ['Declaration', 'Indexing', 'Assignment']
        },
        
        'limitations': {
            'No Pointers': 'Simplified for educational purposes',
            'No Dynamic Memory': 'No malloc/free (managed automatically)',
            'No Structs/Classes': 'Basic types only',
            'No Float/Double': 'Integer arithmetic only',
            'Single File': 'No multi-file compilation',
            'No Optimization': 'Direct translation without optimization'
        },
        
        'future_enhancements': [
            'Add float/double support',
            'Implement structs and classes',
            'Add pointer support',
            'Multi-file compilation',
            'Code optimization',
            'More target languages (Python, JavaScript)',
            'Advanced AI with ML',
            'Web-based interface'
        ],
        
        'thesis_info': {
            'title': 'CodeFlow: An AI-Powered Educational Compiler Framework',
            'type': 'M.Tech Computer Science Project',
            'contribution': '''
• Complete compiler implementation with visualization
• AI-powered chat assistant with 70+ concepts
• Real-time execution animation
• Interactive learning environment
• Rule-based knowledge system (no external APIs)
• Educational tool for compiler design concepts
''',
            'novelty': '''
• Combines compiler with AI assistant
• Visual execution tracing
• Multi-perspective learning (code, flow, memory)
• Interactive Q&A about code
• Comprehensive knowledge base
'''
        }
    }
    
    def __init__(self):
        self.info = self.PROJECT_INFO
    
    def get_info(self, category: str = None) -> Optional[Dict]:
        """Get project information by category"""
        if category is None:
            return self.info
        
        category_lower = category.lower()
        
        # Search in main keys
        if category_lower in self.info:
            return self.info[category_lower]
        
        # Search in nested dicts
        for key, value in self.info.items():
            if isinstance(value, dict):
                if category_lower in key.lower():
                    return value
        
        return None
    
    def search(self, query: str) -> List[Dict]:
        """Search project knowledge"""
        query_lower = query.lower()
        results = []
        
        # Search in all fields
        for key, value in self.info.items():
            if isinstance(value, str) and query_lower in value.lower():
                results.append({'category': key, 'content': value})
            elif isinstance(value, dict):
                for subkey, subvalue in value.items():
                    if isinstance(subvalue, str) and query_lower in subvalue.lower():
                        results.append({'category': f"{key}.{subkey}", 'content': subvalue})
        
        return results
    
    def get_all_topics(self) -> List[str]:
        """Get list of all available topics"""
        topics = list(self.info.keys())
        for key, value in self.info.items():
            if isinstance(value, dict):
                topics.extend([f"{key}.{subkey}" for subkey in value.keys()])
        return topics