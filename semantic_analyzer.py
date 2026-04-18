"""
Semantic Analyzer for pyava compiler
Performs type checking and builds symbol tables
"""

from ast_nodes import *
from typing import Dict, Optional, List
from dataclasses import dataclass, field


@dataclass
class SymbolTable:
    """Represents a scope in the symbol table"""
    symbols: Dict[str, Symbol] = field(default_factory=dict)
    parent: Optional['SymbolTable'] = None
    
    def define(self, name: str, type: Optional[str], kind: str):
        """Define a new symbol in this scope"""
        if name in self.symbols:
            raise SemanticError(f"Symbol '{name}' already defined in current scope")
        self.symbols[name] = Symbol(name=name, type=type, kind=kind)
    
    def lookup(self, name: str) -> Optional[Symbol]:
        """Look up a symbol, checking parent scopes if necessary"""
        if name in self.symbols:
            return self.symbols[name]
        if self.parent:
            return self.parent.lookup(name)
        return None
    
    def update_type(self, name: str, new_type: Optional[str]):
        """Update the type of a symbol"""
        symbol = self.lookup(name)
        if symbol:
            symbol.type = new_type


class SemanticAnalyzer:
    """
    Performs semantic analysis on the AST
    - Builds symbol tables
    - Performs type checking
    - Validates variable and function usage
    """
    
    def __init__(self):
        """Initialize the semantic analyzer"""
        self.global_scope = SymbolTable()
        self.current_scope = self.global_scope
        self.errors: List[str] = []
    
    def analyze(self, program: Program) -> bool:
        """
        Analyze the entire program
        Returns True if no errors, False otherwise
        """
        self.errors = []
        
        try:
            self.visit_program(program)
        except SemanticError as e:
            self.errors.append(str(e))
            return False
        
        return len(self.errors) == 0
    
    def visit_program(self, node: Program):
        """Visit program node"""
        for stmt in node.statements:
            self.visit_statement(stmt)
    
    def visit_statement(self, node: Statement):
        """Visit a statement node"""
        if isinstance(node, ImportStatement):
            self.visit_import_statement(node)
        elif isinstance(node, VariableDeclaration):
            self.visit_variable_declaration(node)
        elif isinstance(node, FunctionDeclaration):
            self.visit_function_declaration(node)
        elif isinstance(node, IfStatement):
            self.visit_if_statement(node)
        elif isinstance(node, WhileStatement):
            self.visit_while_statement(node)
        elif isinstance(node, ForStatement):
            self.visit_for_statement(node)
        elif isinstance(node, ReturnStatement):
            self.visit_return_statement(node)
        elif isinstance(node, TryStatement):
            self.visit_try_statement(node)
        elif isinstance(node, ThrowStatement):
            self.visit_throw_statement(node)
        elif isinstance(node, Block):
            self.visit_block(node)
        elif isinstance(node, ExpressionStatement):
            self.visit_expression(node.expression)
    
    def visit_variable_declaration(self, node: VariableDeclaration):
        """Visit variable declaration"""
        # Check if variable already exists in current scope
        if node.name in self.current_scope.symbols:
            raise SemanticError(f"Variable '{node.name}' already declared")
        
        # Check initialization value type if provided
        var_type = node.type
        
        if node.value:
            value_type = self.infer_type(node.value)
            
            # Type checking
            if var_type and value_type and not self.is_compatible(var_type, value_type):
                self.errors.append(
                    f"Type mismatch: cannot assign {value_type} to {var_type}"
                )
        
        # Define the variable in current scope
        self.current_scope.define(node.name, var_type, 'variable')
    
    def visit_function_declaration(self, node: FunctionDeclaration):
        """Visit function declaration"""
        # Define the function in current scope
        self.current_scope.define(node.name, node.return_type, 'function')
        
        # Create new scope for function body
        prev_scope = self.current_scope
        self.current_scope = SymbolTable(parent=prev_scope)
        
        # Define parameters
        for param_name, param_type in node.parameters:
            self.current_scope.define(param_name, param_type, 'variable')
        
        # Analyze function body
        self.visit_block(node.body)
        
        # Restore previous scope
        self.current_scope = prev_scope
    
    def visit_if_statement(self, node: IfStatement):
        """Visit if statement"""
        # Check condition
        cond_type = self.infer_type(node.condition)
        
        # Analyze branches
        self.visit_block(node.then_branch)
        
        if node.else_branch:
            self.visit_block(node.else_branch)
    
    def visit_while_statement(self, node: WhileStatement):
        """Visit while statement"""
        # Check condition
        cond_type = self.infer_type(node.condition)
        
        # Analyze body
        self.visit_block(node.body)
    
    def visit_for_statement(self, node: ForStatement):
        """Visit for statement"""
        # Create new scope for loop
        prev_scope = self.current_scope
        self.current_scope = SymbolTable(parent=prev_scope)
        
        # Analyze init
        if node.init:
            self.visit_statement(node.init)
        
        # Analyze condition
        if node.condition:
            cond_type = self.infer_type(node.condition)
        
        # Analyze update
        if node.update:
            self.visit_statement(node.update)
        
        # Analyze body
        self.visit_block(node.body)
        
        # Restore previous scope
        self.current_scope = prev_scope
    
    def visit_return_statement(self, node: ReturnStatement):
        """Visit return statement"""
        if node.value:
            return_type = self.infer_type(node.value)
    
    def visit_block(self, node: Block):
        """Visit a block of statements"""
        for stmt in node.statements:
            self.visit_statement(stmt)
    
    def visit_expression(self, node: Expression) -> Optional[str]:
        """Visit an expression and return its type"""
        return self.infer_type(node)
    
    def infer_type(self, node: Expression) -> Optional[str]:
        """
        Infer the type of an expression
        Returns: 'int', 'float', 'string', or None (unknown)
        """
        if isinstance(node, NumberLiteral):
            if isinstance(node.value, int):
                return 'int'
            elif isinstance(node.value, float):
                return 'float'
            return None
        
        elif isinstance(node, StringLiteral):
            return 'string'
        
        elif isinstance(node, Identifier):
            symbol = self.current_scope.lookup(node.name)
            if not symbol:
                raise SemanticError(f"Undefined variable '{node.name}'")
            return symbol.type
        
        elif isinstance(node, BinaryOp):
            left_type = self.infer_type(node.left)
            right_type = self.infer_type(node.right)
            
            # Comparison operators return implicit bool type
            if node.operator in ('==', '!=', '<', '<=', '>', '>='):
                return 'bool'
            
            # Arithmetic operators
            if node.operator in ('+', '-', '*', '/', '%'):
                # Promote to float if either operand is float
                if left_type == 'float' or right_type == 'float':
                    return 'float'
                elif left_type == 'int' and right_type == 'int':
                    return 'int'
                # String concatenation with +
                elif node.operator == '+' and (left_type == 'string' or right_type == 'string'):
                    return 'string'
            
            return None
        
        elif isinstance(node, UnaryOp):
            operand_type = self.infer_type(node.operand)
            if node.operator in ('-', '+'):
                return operand_type  # Preserve numeric type
            return None
        
        elif isinstance(node, FunctionCall):
            # Verify function exists
            symbol = self.current_scope.lookup(node.function_name)
            
            if node.function_name == 'print':
                # print() always returns None
                return None
            
            if not symbol:
                raise SemanticError(f"Undefined function '{node.function_name}'")
            
            if symbol.kind != 'function':
                raise SemanticError(f"'{node.function_name}' is not a function")
            
            # Return the function's return type
            return symbol.type
        
        elif isinstance(node, Assignment):
            symbol = self.current_scope.lookup(node.variable)
            if not symbol:
                # Allow implicit variable declaration (Python-style)
                var_type = self.infer_type(node.value)
                self.current_scope.define(node.variable, var_type, 'variable')
                return var_type
            
            # Type checking
            value_type = self.infer_type(node.value)
            
            if symbol.type and value_type and not self.is_compatible(symbol.type, value_type):
                self.errors.append(
                    f"Type mismatch: cannot assign {value_type} to {symbol.type}"
                )
            
            # Update symbol type if untyped
            if not symbol.type:
                symbol.type = value_type
            
            return value_type
        
        return None
    
    def is_compatible(self, target_type: str, value_type: str) -> bool:
        """Check if a value type is compatible with target type"""
        if target_type == value_type:
            return True
        
        # Allow int to float conversion
        if target_type == 'float' and value_type == 'int':
            return True
        
        # Allow any to any (for untyped variables)
        if target_type is None or value_type is None:
            return True
        
        return False
    
    def visit_import_statement(self, node: ImportStatement):
        """Visit import statement - registers module name in symbol table"""
        # Define the imported module as a symbol
        name = node.alias if node.alias else (
            node.specific_import if node.specific_import else node.module_name
        )
        self.current_scope.define(name, 'module', 'import')
    
    def visit_try_statement(self, node: TryStatement):
        """Visit try-catch statement"""
        # Visit try block
        if node.try_block:
            self.visit_block(node.try_block)
        
        # Visit each catch block
        for catch_block in node.catch_blocks:
            # Create new scope for catch block
            new_scope = SymbolTable(parent=self.current_scope)
            prev_scope = self.current_scope
            self.current_scope = new_scope
            
            # Define exception variable in catch scope
            self.current_scope.define(catch_block.exception_var, catch_block.exception_type, 'exception')
            
            # Visit catch block body
            if catch_block.body:
                self.visit_block(catch_block.body)
            
            self.current_scope = prev_scope
    
    def visit_throw_statement(self, node: ThrowStatement):
        """Visit throw statement"""
        if node.exception:
            self.visit_expression(node.exception)


class SemanticError(Exception):
    """Exception raised for semantic analysis errors"""
    pass

