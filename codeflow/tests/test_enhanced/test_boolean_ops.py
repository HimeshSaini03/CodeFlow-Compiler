"""
Test Boolean Operators Implementation
"""

import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from compiler.compiler import CodeFlowCompiler
from compiler.enhanced.boolean_ops import BooleanOpNode, BooleanOperatorHandler
from compiler.ast_nodes import LiteralNode

class TestBooleanOps(unittest.TestCase):
    
    def setUp(self):
        self.compiler = CodeFlowCompiler()
        self.handler = BooleanOperatorHandler()
    
    def test_and_operator_compiles(self):
        """Test && operator compiles"""
        source = """
        function main() {
            let a: int = 10;
            if (a > 5 && a < 20) {
                print(1);
            }
            return 0;
        }
        """
        result = self.compiler.compile(source)
        self.assertTrue(result.success, f"Compilation failed: {result.errors}")
    
    def test_or_operator_compiles(self):
        """Test || operator compiles"""
        source = """
        function main() {
            let a: int = 10;
            if (a > 100 || a < 20) {
                print(1);
            }
            return 0;
        }
        """
        result = self.compiler.compile(source)
        self.assertTrue(result.success, f"Compilation failed: {result.errors}")
    
    def test_not_operator_compiles(self):
        """Test ! operator compiles"""
        source = """
        function main() {
            let flag: bool = true;
            if (!flag) {
                print(1);
            } else {
                print(0);
            }
            return 0;
        }
        """
        result = self.compiler.compile(source)
        self.assertTrue(result.success, f"Compilation failed: {result.errors}")
    
    def test_combined_operators(self):
        """Test combined && and || operators"""
        source = """
        function main() {
            let a: int = 10;
            let b: int = 20;
            if ((a > 5 && b > 10) || a > 100) {
                print(1);
            }
            return 0;
        }
        """
        result = self.compiler.compile(source)
        self.assertTrue(result.success, f"Compilation failed: {result.errors}")
    
    def test_static_evaluation_and(self):
        """Test static evaluation of AND"""
        node = BooleanOpNode('&&', LiteralNode("1", "bool"), LiteralNode("1", "bool"))
        result = self.handler.evaluate_static(node)
        self.assertEqual(result, "1")
    
    def test_static_evaluation_or(self):
        """Test static evaluation of OR"""
        node = BooleanOpNode('||', LiteralNode("0", "bool"), LiteralNode("1", "bool"))
        result = self.handler.evaluate_static(node)
        self.assertEqual(result, "1")
    
    def test_static_evaluation_not(self):
        """Test static evaluation of NOT"""
        node = BooleanOpNode('!', LiteralNode("1", "bool"))
        result = self.handler.evaluate_static(node)
        self.assertEqual(result, "0")
    
    def test_boolean_validation(self):
        """Test boolean operator validation"""
        node = BooleanOpNode('&&', LiteralNode("1", "bool"), None)
        valid, errors = self.handler.validate(node)
        self.assertFalse(valid)

if __name__ == "__main__":
    unittest.main() 