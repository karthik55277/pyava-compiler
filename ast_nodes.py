"""
Abstract Syntax Tree (AST) node definitions for pyava compiler
Represents the structure of the parsed program
"""

from dataclasses import dataclass
from typing import List, Optional, Any


# Base AST Node
@dataclass
class ASTNode:
    """Base class for all AST nodes"""
    line: int = 0
    column: int = 0


# Expressions
@dataclass
class Expression(ASTNode):
    """Base class for all expressions"""
    pass


@dataclass
class NumberLiteral(Expression):
    """Represents a numeric literal (int or float)"""
    value: Any = 0  # int or float


@dataclass
class StringLiteral(Expression):
    """Represents a string literal"""
    value: str = ""


@dataclass
class Identifier(Expression):
    """Represents a variable or function identifier"""
    name: str = ""


@dataclass
class BinaryOp(Expression):
    """Represents a binary operation (e.g., a + b)"""
    left: Optional[Expression] = None
    operator: str = ""    # '+', '-', '*', '/', '%', '==', '!=', '<', '<=', '>', '>='
    right: Optional[Expression] = None


@dataclass
class UnaryOp(Expression):
    """Represents a unary operation (e.g., -a)"""
    operator: str = ""  # '-', '+'
    operand: Optional[Expression] = None


@dataclass
class FunctionCall(Expression):
    """Represents a function call"""
    function_name: str = ""
    arguments: List[Expression] = None
    
    def __post_init__(self):
        if self.arguments is None:
            self.arguments = []


@dataclass
class Assignment(Expression):
    """Represents variable assignment"""
    variable: str = ""
    value: Optional[Expression] = None


# Statements
@dataclass
class Statement(ASTNode):
    """Base class for all statements"""
    pass


@dataclass
class ExpressionStatement(Statement):
    """Wraps an expression as a statement"""
    expression: Optional[Expression] = None


@dataclass
class Block(Statement):
    """Represents a block of statements"""
    statements: List[Statement] = None
    
    def __post_init__(self):
        if self.statements is None:
            self.statements = []


@dataclass
class IfStatement(Statement):
    """Represents an if-else statement"""
    condition: Optional[Expression] = None
    then_branch: Optional['Block'] = None
    else_branch: Optional['Block'] = None


@dataclass
class WhileStatement(Statement):
    """Represents a while loop"""
    condition: Optional[Expression] = None
    body: Optional['Block'] = None


@dataclass
class ForStatement(Statement):
    """Represents a for loop"""
    init: Optional[Statement] = None
    condition: Optional[Expression] = None
    update: Optional[Statement] = None
    body: Optional['Block'] = None


@dataclass
class ReturnStatement(Statement):
    """Represents a return statement"""
    value: Optional[Expression] = None


@dataclass
class VariableDeclaration(Statement):
    """Represents a variable declaration"""
    name: str = ""
    type: Optional[str] = None  # 'int', 'float', 'string', or None for untyped
    value: Optional[Expression] = None


@dataclass
class FunctionDeclaration(Statement):
    """Represents a function definition"""
    name: str = ""
    parameters: List[tuple] = None
    body: Optional['Block'] = None
    return_type: Optional[str] = None
    
    def __post_init__(self):
        if self.parameters is None:
            self.parameters = []


@dataclass
class ImportStatement(Statement):
    """Represents an import statement"""
    module_name: str = ""           # 'module' or 'module.submodule'
    alias: Optional[str] = None     # 'as' name
    specific_import: Optional[str] = None  # For 'from module import name'


@dataclass
class ThrowStatement(Statement):
    """Represents a throw statement"""
    exception: Optional[Expression] = None  # Exception to throw


@dataclass
class CatchBlock:
    """Represents a catch block in try-catch"""
    exception_type: str = ""        # Type of exception to catch
    exception_var: str = ""         # Variable name to bind exception
    body: Optional['Block'] = None


@dataclass
class TryStatement(Statement):
    """Represents a try-catch statement"""
    try_block: Optional['Block'] = None
    catch_blocks: List[CatchBlock] = None
    
    def __post_init__(self):
        if self.catch_blocks is None:
            self.catch_blocks = []


# Program
@dataclass
class Program(ASTNode):
    """Represents the entire program"""
    statements: List[Statement] = None
    
    def __post_init__(self):
        if self.statements is None:
            self.statements = []


# Symbol table for type tracking
@dataclass
class Symbol:
    """Represents a symbol in the symbol table"""
    name: str = ""
    type: Optional[str] = None  # 'int', 'float', 'string', or None for untyped
    kind: str = ""  # 'variable' or 'function'
    value: Any = None

