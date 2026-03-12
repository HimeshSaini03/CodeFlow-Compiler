from .lexer import Lexer, LexerError
from .parser import Parser, ParseError
from .semantic import SemanticAnalyzer, SemanticError
from .codegen import CodeGenerator
from .ast_nodes import ProgramNode
from typing import Tuple, Optional, List

class CompilationResult:
    def __init__(self):
        self.success = False
        self.c_code: Optional[str] = None
        self.tokens: List = []
        self.ast: Optional[ProgramNode] = None
        self.errors: List[Exception] = []

class CodeFlowCompiler:
    def compile(self, source: str) -> CompilationResult:
        result = CompilationResult()
        
        try:
            lexer = Lexer(source)
            result.tokens = lexer.scan()
        except LexerError as e:
            result.errors.append(e)
            return result

        try:
            parser = Parser(result.tokens)
            result.ast = parser.parse()
        except ParseError as e:
            result.errors.append(e)
            return result

        try:
            analyzer = SemanticAnalyzer()
            analyzer.analyze(result.ast)
            if analyzer.errors:
                result.errors.extend(analyzer.errors)
                return result
        except SemanticError as e:
            result.errors.append(e)
            return result

        try:
            generator = CodeGenerator()
            result.c_code = generator.generate(result.ast)
            result.success = True
        except Exception as e:
            result.errors.append(e)

        return result