"""
Intent Classifier for AI Agent Chat
Rule-based classification (NO ML APIs)
"""

import re
from typing import Dict, List, Optional, Tuple


class IntentClassifier:
    """
    Classifies user questions into intents using rule-based matching.
    Supports 12+ intent types for comprehensive code understanding.
    """
    
    # Intent patterns with keywords
    INTENTS = {
        'code_purpose': {
            'keywords': ['what is this', 'what does this', 'motive', 'purpose', 'used for', 'what for', 'why this code'],
            'patterns': [r'(what|why|how).*this.*(code|program)', r'(purpose|motive|used).*for'],
            'description': 'Explain the purpose/motive of the code'
        },
        'explain_line': {
            'keywords': ['what does line', 'explain line', 'line doing', 'what happens at line', 'line number'],
            'patterns': [r'line\s*(\d+)', r'at line\s*(\d+)'],
            'description': 'Explain what a specific line of code does'
        },
        'show_variables': {
            'keywords': ['variables', 'what variables', 'current state', 'memory', 'show me variables'],
            'patterns': [r'variable[s]?\s+(named\s+)?(\w+)?'],
            'description': 'Show current variables and their values'
        },
        'explain_concept': {
            'keywords': ['what is', 'how does', 'explain', 'what does', 'tell me about', 'define'],
            'patterns': [r'(lexer|parser|ast|token|compiler|syntax|semantic)', r'(stack|heap|memory)', r'(binary|bit|byte)'],
            'description': 'Explain a compiler/CS concept'
        },
        'show_binary': {
            'keywords': ['binary', 'convert to binary', 'binary representation', 'decimal to binary'],
            'patterns': [r'(\d+)\s+to\s+binary', r'binary\s+of\s+(\d+)'],
            'description': 'Show binary conversion of numbers'
        },
        'show_memory': {
            'keywords': ['memory layout', 'memory addresses', 'stack frame', 'where stored'],
            'patterns': [r'address\s+of\s+(\w+)', r'memory\s+(layout|map)'],
            'description': 'Show memory layout and addresses'
        },
        'explain_function': {
            'keywords': ['function', 'what does function', 'how function works', 'function call'],
            'patterns': [r'function\s+(\w+)', r'call\s+to\s+(\w+)'],
            'description': 'Explain function behavior'
        },
        'show_tokens': {
            'keywords': ['tokens', 'tokenize', 'lexical', 'lexer output', 'token stream'],
            'patterns': [r'tokens?\s+(for|of)?\s*(.+)?'],
            'description': 'Show token stream from lexer'
        },
        'show_ast': {
            'keywords': ['ast', 'syntax tree', 'parse tree', 'abstract syntax'],
            'patterns': [r'(ast|tree)\s+(for|of)?\s*(.+)?'],
            'description': 'Show abstract syntax tree'
        },
        'explain_loop': {
            'keywords': ['loop', 'while', 'for', 'iteration', 'iterate'],
            'patterns': [r'(while|for)\s+loop', r'how many times'],
            'description': 'Explain loop execution'
        },
        'explain_condition': {
            'keywords': ['if', 'condition', 'branch', 'decision', 'true false'],
            'patterns': [r'if\s+statement', r'which branch'],
            'description': 'Explain conditional branching'
        },
        'explain_error': {
            'keywords': ['error', 'why error', 'what wrong', 'fix', 'compilation failed'],
            'patterns': [r'error\s+(at|on)?\s*(.+)?', r'fix\s+(this|error)'],
            'description': 'Explain compilation errors and fixes'
        },
        'show_flowchart': {
            'keywords': ['flowchart', 'control flow', 'diagram', 'flow', 'execution path'],
            'patterns': [r'flow\s+(chart|diagram)', r'execution\s+path'],
            'description': 'Show control flow diagram'
        },
        'complexity': {
            'keywords': ['complexity', 'time complexity', 'space complexity', 'big o', 'performance'],
            'patterns': [r'(time|space)\s+complexity', r'big\s*o'],
            'description': 'Analyze time/space complexity'
        },
        'suggest_improvement': {
            'keywords': ['improve', 'optimize', 'better way', 'suggestion', 'recommendation'],
            'patterns': [r'how to (improve|optimize)', r'better way'],
            'description': 'Suggest code improvements'
        }
    }
    
    def __init__(self):
        self.current_intent = None
        self.entities = {}
        self.confidence = 0.0
    
    def classify(self, question: str) -> Dict:
        """
        Classify user question into intent with entities.
        
        Args:
            question: User's question string
            
        Returns:
            dict with 'intent', 'entities', 'confidence', 'description'
        """
        question_lower = question.lower().strip()
        
        best_intent = 'unknown'
        best_score = 0
        best_entities = {}
        
        # Check each intent
        for intent_name, intent_data in self.INTENTS.items():
            score = 0
            entities = {}
            
            # Check keywords
            for keyword in intent_data['keywords']:
                if keyword in question_lower:
                    score += 2
                    break
            
            # Check patterns and extract entities
            for pattern in intent_data['patterns']:
                match = re.search(pattern, question_lower)
                if match:
                    score += 3
                    # Extract entities from groups
                    groups = match.groups()
                    if groups:
                        entities['matches'] = list(groups)
            
            # If this intent is better than previous
            if score > best_score:
                best_score = score
                best_intent = intent_name
                best_entities = entities
        
        # Extract common entities
        best_entities.update(self._extract_common_entities(question))
        
        # Calculate confidence
        confidence = min(1.0, best_score / 5.0)
        
        result = {
            'intent': best_intent,
            'entities': best_entities,
            'confidence': confidence,
            'description': self.INTENTS.get(best_intent, {}).get('description', 'Unknown intent')
        }
        
        self.current_intent = best_intent
        self.entities = best_entities
        self.confidence = confidence
        
        return result
    
    def _extract_common_entities(self, question: str) -> Dict:
        """Extract common entities from question"""
        entities = {}
        
        # Extract line numbers
        line_matches = re.findall(r'line\s*(\d+)', question.lower())
        if line_matches:
            entities['line_numbers'] = [int(n) for n in line_matches]
        
        # Extract variable names
        var_matches = re.findall(r'\b(variable|var)\s+[\'"]?(\w+)[\'"]?', question.lower())
        if var_matches:
            entities['variables'] = [m[1] for m in var_matches]
        
        # Extract function names
        func_matches = re.findall(r'\bfunction\s+[\'"]?(\w+)[\'"]?', question.lower())
        if func_matches:
            entities['functions'] = [m for m in func_matches]
        
        # Extract numbers
        numbers = re.findall(r'\b(\d+)\b', question)
        if numbers:
            entities['numbers'] = [int(n) for n in numbers]
        
        return entities
    
    def get_all_intents(self) -> List[str]:
        """Get list of all supported intents"""
        return list(self.INTENTS.keys())
    
    def get_intent_description(self, intent: str) -> str:
        """Get description of an intent"""
        return self.INTENTS.get(intent, {}).get('description', 'Unknown intent')
    
    def get_suggested_questions(self, intent: str = None) -> List[str]:
        """Get suggested questions for an intent"""
        suggestions = {
            'explain_line': [
                "What does line 5 do?",
                "Explain line 10",
                "What happens at line 3?"
            ],
            'show_variables': [
                "Show me the variables",
                "What variables are declared?",
                "Show current state"
            ],
            'explain_concept': [
                "What is a token?",
                "Explain the lexer",
                "What is an AST?"
            ],
            'show_binary': [
                "Convert 10 to binary",
                "Show binary representation",
                "Binary of 25?"
            ],
            'explain_loop': [
                "How does the loop work?",
                "Explain the for loop",
                "How many iterations?"
            ],
            'explain_condition': [
                "Which branch is taken?",
                "Explain the if statement",
                "True or false?"
            ],
            'show_flowchart': [
                "Show me the flowchart",
                "Control flow diagram",
                "Execution path?"
            ],
            'complexity': [
                "What is the time complexity?",
                "Space complexity?",
                "Big O notation?"
            ]
        }
        
        if intent and intent in suggestions:
            return suggestions[intent]
        
        # Return all suggestions
        all_suggestions = []
        for s in suggestions.values():
            all_suggestions.extend(s)
        
        return all_suggestions