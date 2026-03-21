"""
Response Generator for AI Agent Chat
Generates natural language explanations from templates and knowledge base
"""

from typing import Dict, List, Optional, Any
from .intent_classifier import IntentClassifier


class ResponseGenerator:
    """
    Generates deterministic natural-language explanations
    using template-based responses and knowledge base
    """
    
    def __init__(self, knowledge_base=None):
        self.knowledge_base = knowledge_base
        self.intent_classifier = IntentClassifier()
        
        # Response templates
        self.templates = self._init_templates()
    
    def _init_templates(self) -> Dict:
        """Initialize response templates"""
        return {
            'explain_line': {
                'success': "Line {line_num}: `{code}`\n\n{explanation}\n\n**Variables affected:** {variables}",
                'not_found': "Line {line_num} not found in current code.",
                'no_code': "Unable to retrieve source code."
            },
            'show_variables': {
                'success': "**Current Variables:**\n\n{variables_list}\n\n**Total:** {count} variable(s)",
                'empty': "No variables declared yet."
            },
            'explain_concept': {
                'success': "**{concept}**\n\n{definition}\n\n**Example:**\n{example}\n\n**Related:** {related}",
                'not_found': "Concept '{concept}' not found in knowledge base."
            },
            'code_purpose': {
                'success': "**Code Purpose & Analysis**\n\n{purpose}\n\n**How it works:**\n{how_it_works}\n\n**Key operations:**\n{operations}",
                'unknown': "Unable to determine code purpose. Please provide more context."
            },
            'show_binary': {
                'success': "**Decimal to Binary Conversion**\n\nDecimal: {decimal}\nBinary: {binary}\n\n**Breakdown:**\n{breakdown}",
                'error': "Unable to convert '{value}' to binary."
            },
            'explain_loop': {
                'success': "**Loop Execution**\n\nType: {loop_type}\nIterations: {iterations}\n\n**Execution trace:**\n{trace}",
                'not_found': "No loop found in current code."
            },
            'explain_condition': {
                'success': "**Conditional Branch**\n\nCondition: {condition}\nResult: {result}\n\n**Branch taken:** {branch}",
                'not_found': "No condition found."
            },
            'show_flowchart': {
                'success': "**Control Flow Diagram**\n\n{flowchart}\n\n[Click 'Animation' tab to see interactive flowchart]",
                'error': "Unable to generate flowchart."
            },
            'complexity': {
                'success': "**Complexity Analysis**\n\nTime Complexity: {time}\nSpace Complexity: {space}\n\n**Explanation:** {explanation}",
                'error': "Unable to analyze complexity."
            },
            'explain_error': {
                'success': "**Error Explanation**\n\n**Error:** {error_message}\n\n**Location:** Line {line}\n\n**Why it happened:** {explanation}\n\n**How to fix:**\n{fix}\n\n**Corrected code:**\n```{corrected}```",
                'no_error': "No compilation errors found."
            },
            'suggest_improvement': {
                'success': "**Code Improvements**\n\n{improvements}\n\n**Benefits:** {benefits}",
                'no_suggestions': "Code looks good! No improvements needed."
            }
        }
    
    def generate(self, intent: str, entities: Dict, context: Dict = None) -> str:
        """
        Generate response based on intent and entities.
        
        Args:
            intent: Classified intent type
            entities: Extracted entities from question
            context: Additional context (code, variables, etc.)
            
        Returns:
            Natural language response string
        """
        context = context or {}
        
        # Ensure source_code is a string
        if context.get('source_code') is None:
            context['source_code'] = ''
        
        if intent == 'explain_line':
            return self._explain_line(entities, context)
        elif intent == 'show_variables':
            return self._show_variables(entities, context)
        elif intent == 'explain_concept':
            return self._explain_concept(entities, context)
        elif intent == 'code_purpose':
            return self._code_purpose(entities, context)
        elif intent == 'show_binary':
            return self._show_binary(entities, context)
        elif intent == 'explain_loop':
            return self._explain_loop(entities, context)
        elif intent == 'explain_condition':
            return self._explain_condition(entities, context)
        elif intent == 'show_flowchart':
            return self._show_flowchart(entities, context)
        elif intent == 'complexity':
            return self._complexity(entities, context)
        elif intent == 'explain_error':
            return self._explain_error(entities, context)
        elif intent == 'suggest_improvement':
            return self._suggest_improvement(entities, context)
        else:
            return self._default_response(intent, entities)
    
    def _explain_line(self, entities: Dict, context: Dict) -> str:
        """Generate explanation for a specific line"""
        line_numbers = entities.get('line_numbers', [])
        
        if not line_numbers:
            return "Please specify a line number. Example: 'What does line 5 do?'"
        
        line_num = line_numbers[0]
        source_code = context.get('source_code', '')
        variables = context.get('variables', {})
        
        # Handle empty source code
        if not source_code or not isinstance(source_code, str):
            return self.templates['explain_line']['no_code']
        
        lines = source_code.split('\n')
        
        if line_num < 1 or line_num > len(lines):
            return self.templates['explain_line']['not_found'].format(line_num=line_num)
        
        code = lines[line_num - 1].strip()
        
        # Generate explanation based on code content
        explanation = self._explain_line_content(code, line_num, context)
        
        # Get affected variables
        affected_vars = self._find_affected_variables(code, variables)
        
        return self.templates['explain_line']['success'].format(
            line_num=line_num,
            code=code,
            explanation=explanation,
            variables=', '.join(affected_vars) if affected_vars else 'None'
        )
    
    def _explain_line_content(self, code: str, line_num: int, context: Dict) -> str:
        """Explain what a line of code does"""
        if not code:
            return "Empty line"
        
        code_lower = code.lower()
        
        # Variable declaration
        if 'let' in code_lower and ':' in code:
            parts = code.split(':')
            if len(parts) >= 2:
                var_name = parts[0].replace('let', '').strip()
                var_type = parts[1].split('=')[0].strip()
                return f"Declares variable '{var_name}' of type {var_type}"
        
        # Assignment
        if '=' in code and 'let' not in code_lower:
            parts = code.split('=')
            if len(parts) >= 2:
                var_name = parts[0].strip()
                return f"Assigns a new value to variable '{var_name}'"
        
        # Print statement
        if 'print' in code_lower:
            return "Outputs value(s) to console"
        
        # If statement
        if 'if' in code_lower:
            return "Conditional statement - executes code block if condition is true"
        
        # While loop
        if 'while' in code_lower:
            return "Loop - repeats code block while condition is true"
        
        # For loop
        if 'for' in code_lower:
            return "Loop - iterates with initialization, condition, and update"
        
        # Return statement
        if 'return' in code_lower:
            return "Returns from function with optional value"
        
        # Function declaration
        if 'function' in code_lower:
            return "Function declaration"
        
        return "Executes statement"
    
    def _find_affected_variables(self, code: str, variables: Dict) -> List[str]:
        """Find variables affected by this line"""
        affected = []
        
        # Simple heuristic: find variable names in code
        for var_name in variables.keys():
            if var_name in code:
                affected.append(var_name)
        
        return affected
    
    def _show_variables(self, entities: Dict, context: Dict) -> str:
        """Show current variables"""
        variables = context.get('variables', {})
        
        if not variables:
            return self.templates['show_variables']['empty']
        
        # Format variables
        var_list = []
        for name, info in variables.items():
            if isinstance(info, dict):
                value = info.get('value', '?')
                var_type = info.get('type', 'int')
                address = info.get('address', '0x????')
                var_list.append(f"  • **{name}**: {value} ({var_type}) @ {address}")
            else:
                var_list.append(f"  • **{name}**: {info}")
        
        return self.templates['show_variables']['success'].format(
            variables_list='\n'.join(var_list),
            count=len(variables)
        )
    
    def _explain_concept(self, entities: Dict, context: Dict) -> str:
        """Explain a compiler/CS concept"""
        question = context.get('question', '').lower()
        
        # Check for CodeFlow project questions
        if any(word in question for word in ['codeflow', 'project', 'compiler work', 'how built', 'architecture', 'made of']):
            return self._explain_codeflow_project(question)
        
        # Check against knowledge base if available
        if self.knowledge_base:
            for concept_name, concept_data in self.knowledge_base.items():
                if concept_name.lower() in question:
                    return self.templates['explain_concept']['success'].format(
                        concept=concept_name.upper(),
                        definition=concept_data.get('definition', ''),
                        example=concept_data.get('example', ''),
                        related=', '.join(concept_data.get('related', []))
                    )
        
        # Fallback explanations
        fallback_concepts = {
            'token': {
                'definition': 'A token is the smallest unit of meaning in source code. The lexer breaks code into tokens.',
                'example': 'let x: int = 10; → [LET] [IDENT:x] [COLON] [INT] [EQUAL] [NUMBER:10] [SEMICOLON]',
                'related': ['Lexer', 'Parsing', 'Syntax']
            },
            'lexer': {
                'definition': 'The Lexer (Lexical Analyzer) is the first stage of compilation. It converts source code characters into tokens.',
                'example': 'Input: "if (x > 5)" → Output: [IF] [LPAREN] [IDENT:x] [GREATER] [NUMBER:5] [RPAREN]',
                'related': ['Token', 'Scanner', 'Pattern Matching']
            },
            'parser': {
                'definition': 'The Parser is the second stage of compilation. It takes tokens and builds an Abstract Syntax Tree (AST).',
                'example': 'Tokens → AST: ProgramNode → FunctionNode → BlockNode → Statements',
                'related': ['AST', 'Syntax Tree', 'Grammar']
            },
            'ast': {
                'definition': 'AST (Abstract Syntax Tree) is a tree representation of the syntactic structure of source code.',
                'example': 'let x = 10 → VarDeclNode(name=x, type=int, value=10)',
                'related': ['Parser', 'Syntax Tree', 'Compilation']
            },
            'binary': {
                'definition': 'Binary is a base-2 number system using only 0s and 1s. Computers store all data in binary.',
                'example': 'Decimal 10 = Binary 1010 (1×8 + 0×4 + 1×2 + 0×1)',
                'related': ['Bits', 'Bytes', 'Number Systems']
            }
        }
        
        for concept, data in fallback_concepts.items():
            if concept in question:
                return self.templates['explain_concept']['success'].format(
                    concept=concept.upper(),
                    definition=data['definition'],
                    example=data['example'],
                    related=', '.join(data['related'])
                )
        
        return "I can explain: token, lexer, parser, AST, binary, memory, stack, heap. Ask me about any of these!"
    
    def _explain_codeflow_project(self, question: str) -> str:
        """Explain CodeFlow project"""
        if any(word in question for word in ['purpose', 'motive', 'used', 'for what']):
            return """**CodeFlow Purpose & Motivation**

CodeFlow is an **educational compiler framework** designed to help students understand compiler design concepts through:

**Main Purpose:**
• Visual learning of compilation process
• Interactive AI-powered explanations
• Real-time execution animations
• Bridge theory and practice

**Why It Was Built:**
• Traditional compilers are "black boxes"
• Students struggle with abstract concepts
• Need visual, interactive learning tools
• Make compiler education accessible

**What It Does:**
• Compiles CodeFlow language to C
• Shows tokens, AST, memory layout
• Animates execution flow
• Answers questions via chat
• Explains errors with fixes

**Target Audience:**
• Computer Science students
• Compiler design learners
• Educators teaching compilation

Ask me about:
• "How does CodeFlow work?"
• "What is the architecture?"
• "What technologies are used?"
• "What are the components?"
"""
        
        elif any(word in question for word in ['work', 'how', 'architecture', 'components']):
            return """**CodeFlow Architecture**

**Compilation Pipeline:**
1. **Lexer** → Tokenizes source code
2. **Parser** → Builds AST
3. **Semantic** → Type checking
4. **CodeGen** → Generates C code
5. **GCC** → Compiles to executable

**AI Features:**
• Chat assistant (70+ concepts)
• Binary/Memory visualization
• Execution animation
• Lifecycle diagram

**Technologies:**
• Language: Python 3.10+
• GUI: Tkinter
• Backend: GCC
• AI: Rule-based (no external APIs)

See the Lifecycle tab for visual diagram!
"""
        
        else:
            return """**CodeFlow Compiler Overview**

CodeFlow is an educational compiler that translates a simplified C-like language into C code, with AI-powered visualizations and explanations.

**Key Features:**
• Complete compilation pipeline
• AI chat assistant
• Real-time animations
• 70+ CS concepts knowledge base
• Error explanations

**Try asking:**
• "How does the lexer work?"
• "What is an AST?"
• "Show me the variables"
• "Explain line 5"
"""
    
    def _code_purpose(self, entities: Dict, context: Dict) -> str:
        """Explain code purpose"""
        source_code = context.get('source_code', '')
        
        if not source_code:
            return self.templates['code_purpose']['unknown']
        
        # Analyze code to determine purpose
        purpose = self._analyze_code_purpose(source_code)
        how_it_works = self._analyze_how_it_works(source_code)
        operations = self._analyze_operations(source_code)
        
        return self.templates['code_purpose']['success'].format(
            purpose=purpose,
            how_it_works=how_it_works,
            operations=operations
        )
    
    def _analyze_code_purpose(self, code: str) -> str:
        """Analyze what the code does"""
        code_lower = code.lower()
        
        if 'sum' in code_lower and ('while' in code_lower or 'for' in code_lower):
            return "This code calculates a **sum** using a loop. It iterates through numbers and accumulates a total."
        elif 'sort' in code_lower or ('arr' in code_lower and 'swap' in code_lower):
            return "This code performs **sorting** on an array. It rearranges elements in order."
        elif 'search' in code_lower or ('find' in code_lower and 'arr' in code_lower):
            return "This code performs **searching** in an array. It looks for a specific value."
        elif 'factorial' in code_lower or ('return' in code_lower and '*' in code):
            return "This code calculates a **mathematical operation** (possibly factorial or multiplication)."
        elif 'print' in code_lower and 'if' in code_lower:
            return "This code demonstrates **conditional logic** with output. It makes decisions and displays results."
        elif 'while' in code_lower or 'for' in code_lower:
            return "This code uses **iteration** to repeat operations. It loops through data or conditions."
        else:
            return "This is a **general purpose program** that demonstrates CodeFlow language features including variables, control flow, and output."
    
    def _analyze_how_it_works(self, code: str) -> str:
        """Analyze how the code works"""
        code_lower = code.lower()
        
        steps = []
        
        if 'let' in code_lower:
            steps.append("1. Declares variables")
        if 'while' in code_lower or 'for' in code_lower:
            steps.append("2. Uses loops for iteration")
        if 'if' in code_lower:
            steps.append("3. Makes conditional decisions")
        if 'print' in code_lower:
            steps.append("4. Outputs results to console")
        if 'return' in code_lower:
            steps.append("5. Returns from function")
        
        if not steps:
            steps.append("Executes statements sequentially")
        
        return '\n'.join(steps)
    
    def _analyze_operations(self, code: str) -> str:
        """Analyze key operations in code"""
        operations = []
        
        if '+' in code:
            operations.append("• Addition arithmetic")
        if '-' in code:
            operations.append("• Subtraction arithmetic")
        if '*' in code:
            operations.append("• Multiplication arithmetic")
        if '/' in code:
            operations.append("• Division arithmetic")
        if '=' in code:
            operations.append("• Variable assignment")
        if '==' in code or '>' in code or '<' in code:
            operations.append("• Comparisons")
        if 'print' in code.lower():
            operations.append("• Console output")
        
        if not operations:
            operations.append("• Basic statement execution")
        
        return '\n'.join(operations)
    
    def _show_binary(self, entities: Dict, context: Dict) -> str:
        """Show binary conversion"""
        numbers = entities.get('numbers', [])
        
        if not numbers:
            return "Please specify a number. Example: 'Convert 10 to binary'"
        
        decimal = numbers[0]
        binary = bin(decimal)[2:]  # Remove '0b' prefix
        
        # Create breakdown
        breakdown = []
        for i, bit in enumerate(reversed(binary)):
            power = i
            value = int(bit) * (2 ** power)
            breakdown.append(f"  Bit {i}: {bit} × 2^{power} = {value}")
        
        return self.templates['show_binary']['success'].format(
            decimal=decimal,
            binary=binary,
            breakdown='\n'.join(breakdown)
        )
    
    def _explain_loop(self, entities: Dict, context: Dict) -> str:
        """Explain loop execution"""
        execution_trace = context.get('execution_trace', [])
        
        # Find loop steps
        loop_steps = [s for s in execution_trace if s.get('operation') == 'LOOP']
        
        if not loop_steps:
            return self.templates['explain_loop']['not_found']
        
        iterations = len(loop_steps)
        
        trace = ""
        for i, step in enumerate(loop_steps[:5]):  # Show first 5 iterations
            trace += f"  Iteration {i+1}: {step.get('details', {})}\n"
        
        if len(loop_steps) > 5:
            trace += f"  ... and {len(loop_steps) - 5} more iterations"
        
        return self.templates['explain_loop']['success'].format(
            loop_type='for/while',
            iterations=iterations,
            trace=trace
        )
    
    def _explain_condition(self, entities: Dict, context: Dict) -> str:
        """Explain conditional branching"""
        execution_trace = context.get('execution_trace', [])
        
        # Find condition steps
        cond_steps = [s for s in execution_trace if s.get('operation') == 'CONDITION']
        
        if not cond_steps:
            return self.templates['explain_condition']['not_found']
        
        last_cond = cond_steps[-1]
        condition = last_cond.get('details', {}).get('condition', 'unknown')
        result = last_cond.get('details', {}).get('result', 'unknown')
        branch = "TRUE" if result else "FALSE"
        
        return self.templates['explain_condition']['success'].format(
            condition=condition,
            result=result,
            branch=branch
        )
    
    def _show_flowchart(self, entities: Dict, context: Dict) -> str:
        """Show flowchart"""
        return self.templates['show_flowchart']['success'].format(
            flowchart="See Animation tab for interactive flowchart"
        )
    
    def _complexity(self, entities: Dict, context: Dict) -> str:
        """Analyze complexity"""
        source_code = context.get('source_code', '')
        
        # Simple heuristics
        has_nested_loop = source_code.count('for') > 1 or source_code.count('while') > 1
        has_single_loop = 'for' in source_code or 'while' in source_code
        
        if has_nested_loop:
            time = "O(n²) - Quadratic"
            explanation = "Nested loops typically result in quadratic time complexity"
        elif has_single_loop:
            time = "O(n) - Linear"
            explanation = "Single loop through data results in linear time complexity"
        else:
            time = "O(1) - Constant"
            explanation = "No loops detected - constant time operations"
        
        return self.templates['complexity']['success'].format(
            time=time,
            space="O(1) - Constant (no dynamic allocation)",
            explanation=explanation
        )
    
    def _explain_error(self, entities: Dict, context: Dict) -> str:
        """Explain compilation errors"""
        errors = context.get('errors', [])
        
        if not errors:
            return self.templates['explain_error']['no_error']
        
        error = errors[0]
        
        return self.templates['explain_error']['success'].format(
            error_message=str(error),
            line=error.line if hasattr(error, 'line') else '?',
            explanation="Syntax error detected",
            fix="Check syntax and ensure proper semicolons and brackets",
            corrected="See corrected version above"
        )
    
    def _suggest_improvement(self, entities: Dict, context: Dict) -> str:
        """Suggest code improvements"""
        source_code = context.get('source_code', '')
        
        improvements = []
        benefits = []
        
        # Simple heuristics
        if 'let' in source_code and '=' not in source_code:
            improvements.append("• Initialize variables when declaring")
            benefits.append("Prevents undefined behavior")
        
        if source_code.count('print') > 3:
            improvements.append("• Consider creating a helper function for repeated prints")
            benefits.append("Reduces code duplication")
        
        if 'for' in source_code or 'while' in source_code:
            improvements.append("• Ensure loop has proper termination condition")
            benefits.append("Prevents infinite loops")
        
        if not improvements:
            return self.templates['suggest_improvement']['no_suggestions']
        
        return self.templates['suggest_improvement']['success'].format(
            improvements='\n'.join(improvements),
            benefits='\n'.join(benefits)
        )
    
    def _default_response(self, intent: str, entities: Dict) -> str:
        """Default response for unknown intents"""
        return f"""I understand you're asking about '{intent}'.

I can help you with:
• Explaining specific lines of code
• Showing variables and memory
• Explaining compiler concepts (lexer, parser, AST, etc.)
• Binary conversions
• Control flow and loops
• Error explanations
• **CodeFlow project information**

Try asking: "What does line 5 do?" or "Explain the lexer" or "What is CodeFlow?"
"""