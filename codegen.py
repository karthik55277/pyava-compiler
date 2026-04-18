"""
Intermediate Code Generator for pyava compiler
Generates 3-address code (intermediate representation)
"""

from ast_nodes import *
from typing import List, Optional, Tuple
from dataclasses import dataclass


@dataclass
class ThreeAddressCode:
    """Represents a single 3-address code instruction"""
    result: Optional[str]  # Destination variable (e.g., 't1', 'a')
    operation: str         # Operation (e.g., '+', '*', 'print', 'if', 'goto')
    arg1: Optional[str]    # First argument
    arg2: Optional[str]    # Second argument (for binary operations)
    
    def __str__(self) -> str:
        """Format as string for display"""
        if self.operation in ('print', 'return'):
            return f"{self.operation} {self.arg1}"
        elif self.operation in ('if', 'ifz', 'ifnz'):
            return f"{self.operation} {self.arg1} goto {self.arg2}"
        elif self.operation == 'goto':
            return f"goto {self.arg1}"
        elif self.operation == 'label':
            return f"{self.result}:"
        elif self.arg2:
            return f"{self.result} = {self.arg1} {self.operation} {self.arg2}"
        elif self.arg1:
            return f"{self.result} = {self.arg1}"
        else:
            return f"{self.result} = {self.operation}"


class IntermediateCodeGenerator:
    """
    Generates 3-address code from AST
    Produces an intermediate representation suitable for further optimization
    """
    
    def __init__(self):
        """Initialize the code generator"""
        self.code: List[ThreeAddressCode] = []
        self.temp_counter = 0
        self.label_counter = 0
    
    def generate(self, program: Program) -> List[ThreeAddressCode]:
        """
        Generate intermediate code for the entire program
        
        Args:
            program: The AST to generate code for
            
        Returns:
            List of 3-address code instructions
        """
        self.code = []
        self.temp_counter = 0
        self.label_counter = 0
        
        for stmt in program.statements:
            self.generate_statement(stmt)
        
        return self.code
    
    def new_temp(self) -> str:
        """Generate a new temporary variable"""
        self.temp_counter += 1
        return f"t{self.temp_counter}"
    
    def new_label(self) -> str:
        """Generate a new label"""
        self.label_counter += 1
        return f"L{self.label_counter}"
    
    def emit(self, result: Optional[str], operation: str, 
             arg1: Optional[str] = None, arg2: Optional[str] = None):
        """Emit a 3-address code instruction"""
        instr = ThreeAddressCode(result=result, operation=operation, arg1=arg1, arg2=arg2)
        self.code.append(instr)
    
    def generate_statement(self, node: Statement) -> Optional[str]:
        """Generate code for a statement"""
        if isinstance(node, ImportStatement):
            return self.generate_import_statement(node)
        elif isinstance(node, VariableDeclaration):
            return self.generate_variable_declaration(node)
        elif isinstance(node, FunctionDeclaration):
            return self.generate_function_declaration(node)
        elif isinstance(node, ExpressionStatement):
            self.generate_expression(node.expression)
            return None
        elif isinstance(node, IfStatement):
            return self.generate_if_statement(node)
        elif isinstance(node, WhileStatement):
            return self.generate_while_statement(node)
        elif isinstance(node, ForStatement):
            return self.generate_for_statement(node)
        elif isinstance(node, ReturnStatement):
            return self.generate_return_statement(node)
        elif isinstance(node, TryStatement):
            return self.generate_try_statement(node)
        elif isinstance(node, ThrowStatement):
            return self.generate_throw_statement(node)
        elif isinstance(node, Block):
            return self.generate_block(node)
        
        return None
    
    def generate_variable_declaration(self, node: VariableDeclaration) -> Optional[str]:
        """Generate code for variable declaration"""
        if node.value:
            value_addr = self.generate_expression(node.value)
            self.emit(node.name, '=', value_addr)
            return node.name
        else:
            # No initialization
            self.emit(node.name, '= 0')  # Default to 0
            return node.name
    
    def generate_function_declaration(self, node: FunctionDeclaration) -> Optional[str]:
        """Generate code for function declaration"""
        # Emit function label
        self.emit(node.name, 'label', None)
        
        # Generate code for function body
        self.generate_block(node.body)
        
        # Emit return (if not already present)
        if not self.code or self.code[-1].operation != 'return':
            self.emit(None, 'return', '0')  # Default return 0
        
        return None
    
    def generate_if_statement(self, node: IfStatement) -> Optional[str]:
        """Generate code for if-else statement"""
        else_label = self.new_label()
        end_label = self.new_label()
        
        # Generate condition
        cond_addr = self.generate_expression(node.condition)
        
        # Conditional jump to else
        self.emit(None, 'ifz', cond_addr, else_label)
        
        # Then branch
        self.generate_block(node.then_branch)
        
        # Jump to end
        self.emit(None, 'goto', end_label)
        
        # Else branch (if present)
        self.emit(else_label, 'label')
        if node.else_branch:
            self.generate_block(node.else_branch)
        
        # End label
        self.emit(end_label, 'label')
        
        return None
    
    def generate_while_statement(self, node: WhileStatement) -> Optional[str]:
        """Generate code for while loop"""
        loop_label = self.new_label()
        end_label = self.new_label()
        
        # Loop label
        self.emit(loop_label, 'label')
        
        # Generate condition
        cond_addr = self.generate_expression(node.condition)
        
        # Conditional jump to end
        self.emit(None, 'ifz', cond_addr, end_label)
        
        # Loop body
        self.generate_block(node.body)
        
        # Jump back to loop
        self.emit(None, 'goto', loop_label)
        
        # End label
        self.emit(end_label, 'label')
        
        return None
    
    def generate_for_statement(self, node: ForStatement) -> Optional[str]:
        """Generate code for for loop"""
        loop_label = self.new_label()
        end_label = self.new_label()
        update_label = self.new_label()
        
        # Initialization
        if node.init:
            self.generate_statement(node.init)
        
        # Loop label
        self.emit(loop_label, 'label')
        
        # Condition
        if node.condition:
            cond_addr = self.generate_expression(node.condition)
            self.emit(None, 'ifz', cond_addr, end_label)
        
        # Loop body
        self.generate_block(node.body)
        
        # Update label
        self.emit(update_label, 'label')
        
        # Update
        if node.update:
            self.generate_statement(node.update)
        
        # Jump back to loop
        self.emit(None, 'goto', loop_label)
        
        # End label
        self.emit(end_label, 'label')
        
        return None
    
    def generate_return_statement(self, node: ReturnStatement) -> Optional[str]:
        """Generate code for return statement"""
        if node.value:
            value_addr = self.generate_expression(node.value)
            self.emit(None, 'return', value_addr)
        else:
            self.emit(None, 'return', '0')
        
        return None
    
    def generate_block(self, node: Block) -> Optional[str]:
        """Generate code for a block of statements"""
        for stmt in node.statements:
            self.generate_statement(stmt)
        
        return None
    
    def generate_expression(self, node: Expression) -> str:
        """
        Generate code for an expression
        Returns the address of the result
        """
        if isinstance(node, NumberLiteral):
            return str(node.value)
        
        elif isinstance(node, StringLiteral):
            return f'"{node.value}"'
        
        elif isinstance(node, Identifier):
            return node.name
        
        elif isinstance(node, BinaryOp):
            return self.generate_binary_op(node)
        
        elif isinstance(node, UnaryOp):
            return self.generate_unary_op(node)
        
        elif isinstance(node, FunctionCall):
            return self.generate_function_call(node)
        
        elif isinstance(node, Assignment):
            return self.generate_assignment(node)
        
        return "0"  # Default
    
    def generate_binary_op(self, node: BinaryOp) -> str:
        """Generate code for binary operation"""
        left_addr = self.generate_expression(node.left)
        right_addr = self.generate_expression(node.right)
        
        result = self.new_temp()
        self.emit(result, node.operator, left_addr, right_addr)
        
        return result
    
    def generate_unary_op(self, node: UnaryOp) -> str:
        """Generate code for unary operation"""
        operand_addr = self.generate_expression(node.operand)
        
        result = self.new_temp()
        self.emit(result, node.operator, operand_addr)
        
        return result
    
    def generate_function_call(self, node: FunctionCall) -> str:
        """Generate code for function call"""
        # Generate code for arguments
        arg_addrs = [self.generate_expression(arg) for arg in node.arguments]
        
        # Handle print specially
        if node.function_name == 'print':
            for arg_addr in arg_addrs:
                self.emit(None, 'print', arg_addr)
            return '0'  # print returns dummy value
        
        # Regular function call
        result = self.new_temp()
        # Store argument addresses temporarily
        for i, arg_addr in enumerate(arg_addrs):
            self.emit(f'arg{i}', '=', arg_addr)
        
        self.emit(result, 'call', node.function_name, str(len(arg_addrs)))
        
        return result
    
    def generate_assignment(self, node: Assignment) -> str:
        """Generate code for variable assignment"""
        value_addr = self.generate_expression(node.value)
        self.emit(node.variable, '=', value_addr)
        
        return node.variable
    
    def generate_import_statement(self, node: ImportStatement) -> Optional[str]:
        """Generate code for import statement"""
        # Emit import as a comment-like instruction
        if node.specific_import:
            module_name = f"from {node.module_name} import {node.specific_import}"
        else:
            module_name = f"import {node.module_name}"
        
        if node.alias:
            module_name += f" as {node.alias}"
        
        self.emit(None, 'import', module_name)
        return None
    
    def generate_try_statement(self, node: TryStatement) -> Optional[str]:
        """Generate code for try-catch statement"""
        # Try block label
        try_label = self.new_label()
        except_label = self.new_label()
        end_label = self.new_label()
        
        # Emit try label
        self.emit(try_label, 'label')
        
        # Generate try block code
        if node.try_block:
            self.generate_block(node.try_block)
        
        # Jump to end if no exception
        self.emit(None, 'goto', end_label)
        
        # Generate catch blocks
        for i, catch_block in enumerate(node.catch_blocks):
            catch_num = self.new_label()
            self.emit(catch_num, 'label')
            self.emit(None, 'catch', catch_block.exception_type, catch_block.exception_var)
            
            if catch_block.body:
                self.generate_block(catch_block.body)
            
            self.emit(None, 'goto', end_label)
        
        # End label
        self.emit(end_label, 'label')
        
        return None
    
    def generate_throw_statement(self, node: ThrowStatement) -> Optional[str]:
        """Generate code for throw statement"""
        if node.exception:
            exception_addr = self.generate_expression(node.exception)
            self.emit(None, 'throw', exception_addr)
        
        return None
    
    def print_code(self) -> str:
        """Return a formatted string of all generated code"""
        output = []
        for i, instr in enumerate(self.code, 1):
            output.append(f"{i:3d}: {str(instr)}")
        
        return '\n'.join(output)

