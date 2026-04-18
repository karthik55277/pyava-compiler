"""
pyava Compiler - Main entry point
Orchestrates all compilation phases
"""

from lexer import Lexer, LexerError
from parser import Parser, ParserError
from semantic_analyzer import SemanticAnalyzer, SemanticError
from codegen import IntermediateCodeGenerator
from token_definitions import Token, TokenType
import sys


class CompilationPhase:
    """Enum-like class for compilation phases"""
    LEXICAL = "Lexical Analysis"
    PARSING = "Parsing"
    SEMANTIC = "Semantic Analysis"
    CODEGEN = "Code Generation"


class CompilationResult:
    """Represents the result of compilation"""
    
    def __init__(self):
        self.success = False
        self.tokens: list = []
        self.ast = None
        self.intermediate_code: list = []
        self.errors: list = []
        self.warnings: list = []


class PyavaCompiler:
    """
    Main compiler class that orchestrates all compilation phases
    """
    
    def __init__(self, verbose: bool = False):
        """Initialize the compiler"""
        self.verbose = verbose
        self.result = CompilationResult()
    
    def compile(self, source_code: str) -> CompilationResult:
        """
        Compile pyava source code
        
        Args:
            source_code: The pyava source code
            
        Returns:
            CompilationResult with status and intermediate code
        """
        self.result = CompilationResult()
        
        try:
            # Phase 1: Lexical Analysis
            if self.verbose:
                print(f"\n=== {CompilationPhase.LEXICAL} ===")
            
            tokens = self._lexical_analysis(source_code)
            self.result.tokens = tokens
            
            if self.verbose:
                print(f"Successfully tokenized: {len(tokens)} tokens")
                if len(tokens) <= 50:
                    for token in tokens[:-1]:  # Skip EOF
                        print(f"  {token}")
            
            # Phase 2: Parsing
            if self.verbose:
                print(f"\n=== {CompilationPhase.PARSING} ===")
            
            ast = self._parse(tokens)
            self.result.ast = ast
            
            if self.verbose:
                print("Successfully parsed into AST")
            
            # Phase 3: Semantic Analysis
            if self.verbose:
                print(f"\n=== {CompilationPhase.SEMANTIC} ===")
            
            if not self._semantic_analysis(ast):
                self.result.success = False
                return self.result
            
            if self.verbose:
                print("Semantic analysis passed")
            
            # Phase 4: Code Generation
            if self.verbose:
                print(f"\n=== {CompilationPhase.CODEGEN} ===")
            
            code = self._code_generation(ast)
            self.result.intermediate_code = code
            
            if self.verbose:
                print(f"Generated {len(code)} instructions")
            
            self.result.success = True
            
        except (LexerError, ParserError, SemanticError) as e:
            self.result.errors.append(str(e))
            self.result.success = False
        
        return self.result
    
    def _lexical_analysis(self, source_code: str) -> list:
        """Phase 1: Lexical Analysis"""
        lexer = Lexer(source_code)
        return lexer.tokenize()
    
    def _parse(self, tokens: list) -> object:
        """Phase 2: Parsing"""
        parser = Parser(tokens)
        return parser.parse()
    
    def _semantic_analysis(self, ast: object) -> bool:
        """Phase 3: Semantic Analysis"""
        analyzer = SemanticAnalyzer()
        success = analyzer.analyze(ast)
        
        if not success:
            self.result.errors.extend(analyzer.errors)
        
        return success
    
    def _code_generation(self, ast: object) -> list:
        """Phase 4: Code Generation"""
        codegen = IntermediateCodeGenerator()
        return codegen.generate(ast)
    
    def print_result(self):
        """Print compilation result"""
        if self.result.success:
            print("\n[SUCCESS] Compilation successful!\n")
            print("=== INTERMEDIATE CODE ===\n")
            
            codegen = IntermediateCodeGenerator()
            # Regenerate for nice formatting
            for i, instr in enumerate(self.result.intermediate_code, 1):
                print(f"{i:3d}: {str(instr)}")
        else:
            print("\n[ERROR] Compilation failed!\n")
            print("=== ERRORS ===\n")
            for error in self.result.errors:
                print(f"  ERROR: {error}")
            
            if self.result.warnings:
                print("\n=== WARNINGS ===\n")
                for warning in self.result.warnings:
                    print(f"  WARNING: {warning}")


def main():
    """Main entry point for command-line usage"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='pyava Compiler - Compile pyava source code to intermediate code'
    )
    parser.add_argument('input_file', help='Input pyava source file')
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    parser.add_argument('-o', '--output', help='Output file for intermediate code')
    
    args = parser.parse_args()
    
    try:
        with open(args.input_file, 'r') as f:
            source_code = f.read()
    except FileNotFoundError:
        print(f"Error: File '{args.input_file}' not found")
        sys.exit(1)
    except IOError as e:
        print(f"Error reading file: {e}")
        sys.exit(1)
    
    # Compile
    compiler = PyavaCompiler(verbose=args.verbose)
    result = compiler.compile(source_code)
    
    # Print result
    compiler.print_result()
    
    # Write output if specified
    if args.output and result.success:
        try:
            with open(args.output, 'w') as f:
                for instr in result.intermediate_code:
                    f.write(str(instr) + '\n')
            print(f"Output written to '{args.output}'")
        except IOError as e:
            print(f"Error writing output: {e}")
            sys.exit(1)
    
    # Exit with appropriate code
    sys.exit(0 if result.success else 1)


if __name__ == '__main__':
    main()

