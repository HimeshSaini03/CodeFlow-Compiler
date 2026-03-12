"""
AI Visual Agent Core
Analyzes compiled code and generates educational visualizations
"""

from typing import Dict, List, Any
from compiler.ast_nodes import *


class ExecutionStep:
    """Represents a single step in code execution"""
    
    def __init__(self, step_num: int, operation: str, 
                 details: Dict[str, Any], variables: Dict[str, Any]):
        self.step_num = step_num
        self.operation = operation
        self.details = details
        self.variables = variables.copy()
    
    def to_dict(self) -> dict:
        return {
            'step': self.step_num,
            'operation': self.operation,
            'details': self.details,
            'variables': self.variables
        }


class AIVisualAgent:
    """
    AI Agent that analyzes code and generates visualizations
    
    Features:
    - Binary conversion display
    - Memory layout simulation
    - Execution trace
    - Natural language explanations
    """
    
    def __init__(self):
        self.execution_trace: List[ExecutionStep] = []
    
    def analyze(self, result, source_code: str) -> Dict[str, Any]:
        """
        Analyze compiled code and generate all visualizations
        
        Args:
            result: Compilation result from compiler
            source_code: Original source code
        
        Returns:
            Dictionary containing all visualizations
        """
        if not result.success:
            return {
                'success': False,
                'error': str(result.errors[0]) if result.errors else "Compilation failed"
            }
        
        # Generate execution trace
        self.execution_trace = self._generate_trace(result.ast, source_code)
        
        # Generate all visualizations
        return {
            'success': True,
            'binary': self._generate_binary(result.ast),
            'memory': self._generate_memory(),
            'execution_trace': [step.to_dict() for step in self.execution_trace],
            'explanations': self._generate_explanations()
        }
    
    def _generate_trace(self, ast, source: str) -> List[ExecutionStep]:
        """Generate step-by-step execution trace"""
        trace = []
        variables = {}
        step_num = 0
        
        if not ast or not ast.functions:
            return trace
        
        for func in ast.functions:
            if func.name == "main":
                for stmt in func.body.statements:
                    step_num += 1
                    
                    if isinstance(stmt, VarDeclNode):
                        value = stmt.value.value if stmt.value else "0"
                        variables[stmt.name] = {'type': stmt.type, 'value': value}
                        trace.append(ExecutionStep(
                            step_num, "VAR_DECL",
                            {'variable': stmt.name, 'value': value},
                            variables
                        ))
                    
                    elif isinstance(stmt, AssignNode):
                        value = stmt.value.value if hasattr(stmt.value, 'value') else "?"
                        if stmt.name in variables:
                            variables[stmt.name]['value'] = value
                        trace.append(ExecutionStep(
                            step_num, "ASSIGN",
                            {'variable': stmt.name, 'value': value},
                            variables
                        ))
                    
                    elif isinstance(stmt, PrintNode):
                        trace.append(ExecutionStep(
                            step_num, "PRINT",
                            {'arguments': 'output'},
                            variables
                        ))
                    
                    elif isinstance(stmt, IfNode):
                        trace.append(ExecutionStep(
                            step_num, "CONDITION",
                            {'type': 'if'},
                            variables
                        ))
                    
                    elif isinstance(stmt, WhileNode):
                        trace.append(ExecutionStep(
                            step_num, "LOOP",
                            {'type': 'while'},
                            variables
                        ))
                    
                    elif isinstance(stmt, ReturnNode):
                        trace.append(ExecutionStep(
                            step_num, "RETURN",
                            {'value': '0'},
                            variables
                        ))
        
        return trace
    
    def _generate_binary(self, ast) -> Dict:
        """Generate binary conversion visualizations"""
        numbers = self._extract_numbers(ast)
        conversions = []
        
        for num in numbers:
            binary = bin(num)[2:]
            bit_breakdown = self._get_bit_breakdown(num, binary)
            
            visual = f"""
  ╔════════════════════════════════════════╗
  ║  DECIMAL TO BINARY CONVERSION          ║
  ╠════════════════════════════════════════╣
  ║  Decimal: {num:<26} ║
  ║  Binary:  {binary:<26} ║
  ║  Bits:    {len(binary):<26} ║
  ╠════════════════════════════════════════╣
  ║  Breakdown:                             ║
  {bit_breakdown}
  ╚════════════════════════════════════════╝
"""
            conversions.append({
                'decimal': num,
                'binary': binary,
                'visual': visual
            })
        
        return {'success': True, 'conversions': conversions}
    
    def _get_bit_breakdown(self, decimal: int, binary: str) -> str:
        """Get detailed bit breakdown"""
        lines = []
        for i, bit in enumerate(reversed(binary)):
            power = i
            value = int(bit) * (2 ** power)
            lines.append(f"  ║    Bit {i}: {bit} × 2^{power} = {value:<20} ║")
        return "\n".join(lines)
    
    def _extract_numbers(self, node, numbers=None):
        """Extract all number literals from AST"""
        if numbers is None:
            numbers = []
        
        if isinstance(node, LiteralNode) and node.type == "int":
            try:
                numbers.append(int(node.value))
            except:
                pass
        
        for attr in dir(node):
            if not attr.startswith('_'):
                val = getattr(node, attr)
                if isinstance(val, ASTNode):
                    self._extract_numbers(val, numbers)
                elif isinstance(val, list):
                    for item in val:
                        if isinstance(item, ASTNode):
                            self._extract_numbers(item, numbers)
        
        return numbers
    
    def _generate_memory(self) -> Dict:
        """Generate memory layout visualization"""
        if not self.execution_trace:
            return {'success': False, 'error': 'No execution trace'}
        
        final_vars = self.execution_trace[-1].variables
        address = 0x1000
        
        visual = f"""
  ╔════════════════════════════════════════════════════════╗
  ║  MEMORY LAYOUT (Stack Frame - main function)           ║
  ╠════════════════════════════════════════════════════════╣
  ║  Address    │  Variable  │  Type  │  Value  │  Size   ║
  ╠════════════════════════════════════════════════════════╣
"""
        
        for name, info in final_vars.items():
            visual += f"  ║  0x{address:04X}   │  {name:<8}  │  {info['type']:<4}  │  {info['value']:<5}  │  4 bytes║\n"
            address += 4
        
        visual += f"""  ╚════════════════════════════════════════════════════════╝
  
  Total Variables: {len(final_vars)}
  Total Memory: {len(final_vars) * 4} bytes
"""
        
        return {'success': True, 'visual': visual}
    
    def _generate_explanations(self) -> Dict:
        """Generate natural language explanations"""
        text = """
  ╔════════════════════════════════════════════════════════╗
  ║  EXECUTION EXPLANATION                                 ║
  ╠════════════════════════════════════════════════════════╣
"""
        
        for step in self.execution_trace:
            if step.step_num == 1:
                text += f"  ║  Step {step.step_num}: Declared variable '{step.details['variable']}' = {step.details['value']}\n"
            elif step.operation == "VAR_DECL":
                text += f"  ║  Step {step.step_num}: Declared variable '{step.details['variable']}' = {step.details['value']}\n"
            elif step.operation == "ASSIGN":
                text += f"  ║  Step {step.step_num}: Assigned {step.details['value']} to '{step.details['variable']}'\n"
            elif step.operation == "PRINT":
                text += f"  ║  Step {step.step_num}: Output printed to console\n"
            elif step.operation == "CONDITION":
                text += f"  ║  Step {step.step_num}: Evaluated condition (if statement)\n"
            elif step.operation == "LOOP":
                text += f"  ║  Step {step.step_num}: Executed loop iteration\n"
            elif step.operation == "RETURN":
                text += f"  ║  Step {step.step_num}: Returned from function\n"
        
        text += f"""  ╠════════════════════════════════════════════════════════╣
  ║  Total Steps: {len(self.execution_trace):<44} ║
  ╚════════════════════════════════════════════════════════╝
"""
        
        return {'success': True, 'text': text}
    
    def get_step_by_step(self) -> List[Dict]:
        """Get step-by-step execution trace"""
        return [step.to_dict() for step in self.execution_trace]
    
    def reset(self):
        """Reset agent state"""
        self.execution_trace = []