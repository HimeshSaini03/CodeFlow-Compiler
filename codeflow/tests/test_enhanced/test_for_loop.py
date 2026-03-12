"""
Test For Loop Implementation
"""

import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from compiler.compiler import CodeFlowCompiler
from compiler.enhanced.for_loop import ForLoopDesugarer, ForLoopNode
from compiler.ast_nodes import BlockNode, LiteralNode, VariableNode, AssignNode, BinaryOpNode

class TestForLoop(unittest.TestCase):
    
    def setUp(self):
        self.compiler = CodeFlowCompiler()
        self.desugarer = ForLoopDesugarer()
    
    def test_basic_for_loop_compiles(self):
        """Test that basic for loop compiles without errors"""
        source = """
        function main() {
            for (let i: int = 0; i < 5; i = i + 1) {
                print(i);
            }
            return 0;
        }
        """
        result = self.compiler.compile(source)
        self.assertTrue(result.success, f"Compilation failed: {result.errors}")
    
    def test_for_loop_with_existing_var(self):
        """Test for loop with pre-declared variable"""
        source = """
        function main() {
            let i: int = 0;
            for (i = 0; i < 3; i = i + 1) {
                print(i);
            }
            return 0;
        }
        """
        result = self.compiler.compile(source)
        self.assertTrue(result.success, f"Compilation failed: {result.errors}")
    
    def test_nested_for_loops(self):
        """Test nested for loops"""
        source = """
        function main() {
            for (let i: int = 0; i < 2; i = i + 1) {
                for (let j: int = 0; j < 2; j = j + 1) {
                    print(i + j);
                }
            }
            return 0;
        }
        """
        result = self.compiler.compile(source)
        self.assertTrue(result.success, f"Compilation failed: {result.errors}")
    
    def test_for_loop_desugaring(self):
        """Test that for loop desugars correctly"""
        init = AssignNode("i", LiteralNode("0", "int"))
        condition = BinaryOpNode(VariableNode("i"), "<", LiteralNode("5", "int"))
        update = AssignNode("i", BinaryOpNode(VariableNode("i"), "+", LiteralNode("1", "int")))
        body = BlockNode([])
        
        for_loop = ForLoopNode(init, condition, update, body)
        desugared = self.desugarer.desugar(for_loop)
        
        self.assertEqual(len(desugared), 2)  # init + while
        self.assertIsNotNone(desugared[0])   # init statement
        self.assertIsNotNone(desugared[1])   # while loop
    
    def test_for_loop_validation(self):
        """Test for loop validation"""
        init = None
        condition = None  # Missing condition
        update = AssignNode("i", LiteralNode("1", "int"))
        body = BlockNode([])
        
        for_loop = ForLoopNode(init, condition, update, body)
        valid, errors = self.desugarer.validate(for_loop)
        
        self.assertFalse(valid)
        self.assertTrue(any("condition" in e for e in errors))

if __name__ == "__main__":
    unittest.main()