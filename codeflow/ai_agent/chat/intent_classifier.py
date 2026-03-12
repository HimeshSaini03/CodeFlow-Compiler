"""
Intent Classifier for Chat
Understands user questions about code
"""

from typing import Dict, List, Optional


class IntentClassifier:
    """
    Classifies user questions into intents
    Rule-based (no ML needed for this scope)
    """
    
    INTENTS = {
        'explain_line': ['what does line', 'explain line', 'line doing', 'what happens at'],
        'show_flowchart': ['flowchart', 'control flow', 'diagram', 'show flow'],
        'explain_error': ['why error', 'what wrong', 'fix this', 'error meaning'],
        'show_variables': ['variables', 'what variables', 'current state', 'memory'],
        'explain_concept': ['what is', 'how does', 'explain', 'what does', 'tell me about'],
        'show_binary': ['binary', 'convert to binary', 'binary representation'],
        'show_memory': ['memory', 'memory layout', 'addresses', 'stack'],
        'explain_function': ['function', 'what does function', 'how function works'],
        'show_tokens': ['tokens', 'tokenize', 'lexical', 'lexer'],
        'show_ast': ['ast', 'syntax tree', 'parse tree', 'abstract syntax'],
        'explain_loop': ['loop', 'while', 'for', 'iteration'],
        'explain_condition': ['if', 'condition', 'branch', 'decision']
    }
    
    def __init__(self):
        self.current_intent = None
        self.entities = {}
    
    def classify(self, question: str) -> Dict:
        """
        Classify question and extract entities
        
        Returns:
            dict with 'intent', 'entities', 'confidence'
        """
        question_lower = question.lower()
        
        best_intent = 'unknown'
        best_score = 0
        
        for intent, keywords in self.INTENTS.items():
            for keyword in keywords:
                if keyword in question_lower:
                    # Extract entities (line numbers, variable names, etc.)
                    entities = self._extract_entities(question)
                    
                    return {
                        'intent': intent,
                        'entities': entities,
                        'confidence': 0.8
                    }
        
        return {
            'intent': 'unknown',
            'entities': {},
            'confidence': 0.3
        }
    
    def _extract_entities(self, question: str) -> Dict:
        """Extract entities from question"""
        entities = {}
        
        # Extract line numbers
        import re
        line_nums = re.findall(r'\bline\s*(\d+)\b', question.lower())
        if line_nums:
            entities['line_numbers'] = [int(n) for n in line_nums]
        
        # Extract variable names (simple heuristic)
        var_matches = re.findall(r"\b(variable|var)\s*['\"]?(\w+)['\"]?", question.lower())
        if var_matches:
            entities['variables'] = [m[1] for m in var_matches]
        
        # Extract function names
        func_matches = re.findall(r"\b(function|func)\s*['\"]?(\w+)['\"]?", question.lower())
        if func_matches:
            entities['functions'] = [m[1] for m in func_matches]
        
        return entities