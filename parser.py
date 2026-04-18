"""
Parser for pyava compiler
Builds an Abstract Syntax Tree (AST) from tokens
Uses recursive descent parsing
"""

from token_definitions import Token, TokenType
from ast_nodes import *
from typing import List, Optional


class Parser:
    """
    Recursive descent parser for pyava
    Converts token stream into an Abstract Syntax Tree
    """
    
    def __init__(self, tokens: List[Token]):
        """
        Initialize parser with token stream
        
        Args:
            tokens: List of tokens from the lexer
        """
        self.tokens = tokens
        self.position = 0
    
    def current_token(self) -> Optional[Token]:
        """Get current token without consuming it"""
        if self.position >= len(self.tokens):
            return None
        return self.tokens[self.position]
    
    def peek_token(self, offset: int = 1) -> Optional[Token]:
        """Look ahead at a token"""
        pos = self.position + offset
        if pos >= len(self.tokens):
            return None
        return self.tokens[pos]
    
    def advance(self) -> Token:
        """Consume and return the current token"""
        token = self.current_token()
        self.position += 1
        return token
    
    def expect(self, token_type: TokenType) -> Token:
        """Consume a token of expected type, otherwise raise error"""
        token = self.current_token()
        if not token or token.type != token_type:
            raise ParserError(
                f"Expected {token_type.name}, got {token.type.name if token else 'EOF'} "
                f"at line {token.line if token else '?'}, column {token.column if token else '?'}"
            )
        return self.advance()
    
    def match(self, *token_types: TokenType) -> bool:
        """Check if current token matches any of the given types"""
        token = self.current_token()
        if not token:
            return False
        return token.type in token_types
    
    def parse(self) -> Program:
        """Parse the entire program"""
        statements = []
        
        while not self.match(TokenType.EOF):
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)
        
        return Program(statements=statements)
    
    def parse_statement(self) -> Optional[Statement]:
        """Parse a single statement"""
        # Import statement
        if self.match(TokenType.IMPORT, TokenType.FROM):
            return self.parse_import_statement()
        
        # Variable declaration (Java-style with type)
        if self.match(TokenType.INT, TokenType.FLOAT, TokenType.STRING_TYPE):
            return self.parse_variable_declaration()
        
        # Function declaration
        if self.match(TokenType.DEF):
            return self.parse_function_declaration()
        
        # Try-catch statement
        if self.match(TokenType.TRY):
            return self.parse_try_statement()
        
        # Throw statement
        if self.match(TokenType.THROW):
            return self.parse_throw_statement()
        
        # Control structures
        if self.match(TokenType.IF):
            return self.parse_if_statement()
        
        if self.match(TokenType.WHILE):
            return self.parse_while_statement()
        
        if self.match(TokenType.FOR):
            return self.parse_for_statement()
        
        if self.match(TokenType.RETURN):
            return self.parse_return_statement()
        
        # Block
        if self.match(TokenType.LBRACE):
            return self.parse_block()
        
        # Expression statement or assignment
        return self.parse_expression_statement()
    
    def parse_variable_declaration(self) -> VariableDeclaration:
        """Parse variable declaration like: int a = 5;"""
        type_token = self.advance()
        type_name = type_token.value
        
        name_token = self.expect(TokenType.IDENTIFIER)
        name = name_token.value
        
        value = None
        if self.match(TokenType.ASSIGN):
            self.advance()
            value = self.parse_expression()
        
        self.expect(TokenType.SEMICOLON)
        
        return VariableDeclaration(name=name, type=type_name, value=value)
    
    def parse_function_declaration(self) -> FunctionDeclaration:
        """Parse function declaration: def add(a, b) { return a + b; }"""
        self.expect(TokenType.DEF)
        
        name_token = self.expect(TokenType.IDENTIFIER)
        name = name_token.value
        
        # Parse parameters
        self.expect(TokenType.LPAREN)
        parameters = []
        
        while not self.match(TokenType.RPAREN):
            param_token = self.expect(TokenType.IDENTIFIER)
            param_name = param_token.value
            
            # Check for type annotation
            param_type = None
            if self.match(TokenType.COLON):
                self.advance()
                type_token = self.expect(TokenType.INT, TokenType.FLOAT, TokenType.STRING_TYPE)
                param_type = type_token.value
            
            parameters.append((param_name, param_type))
            
            if self.match(TokenType.COMMA):
                self.advance()
        
        self.expect(TokenType.RPAREN)
        
        # Parse body
        body = self.parse_block()
        
        return FunctionDeclaration(name=name, parameters=parameters, body=body)
    
    def parse_if_statement(self) -> IfStatement:
        """Parse if-else statement"""
        self.expect(TokenType.IF)
        self.expect(TokenType.LPAREN)
        condition = self.parse_expression()
        self.expect(TokenType.RPAREN)
        
        then_branch = self.parse_block()
        
        else_branch = None
        if self.match(TokenType.ELSE):
            self.advance()
            else_branch = self.parse_block()
        
        return IfStatement(condition=condition, then_branch=then_branch, else_branch=else_branch)
    
    def parse_while_statement(self) -> WhileStatement:
        """Parse while loop"""
        self.expect(TokenType.WHILE)
        self.expect(TokenType.LPAREN)
        condition = self.parse_expression()
        self.expect(TokenType.RPAREN)
        
        body = self.parse_block()
        
        return WhileStatement(condition=condition, body=body)
    
    def parse_for_statement(self) -> ForStatement:
        """Parse for loop"""
        self.expect(TokenType.FOR)
        self.expect(TokenType.LPAREN)
        
        # Parse init
        init = None
        if not self.match(TokenType.SEMICOLON):
            if self.match(TokenType.INT, TokenType.FLOAT, TokenType.STRING_TYPE):
                init = self.parse_variable_declaration()
            else:
                expr = self.parse_expression()
                init = ExpressionStatement(expression=expr)
                self.expect(TokenType.SEMICOLON)
        else:
            self.expect(TokenType.SEMICOLON)
        
        # Parse condition
        condition = None
        if not self.match(TokenType.SEMICOLON):
            condition = self.parse_expression()
        self.expect(TokenType.SEMICOLON)
        
        # Parse update
        update = None
        if not self.match(TokenType.RPAREN):
            expr = self.parse_expression()
            update = ExpressionStatement(expression=expr)
        
        self.expect(TokenType.RPAREN)
        
        body = self.parse_block()
        
        return ForStatement(init=init, condition=condition, update=update, body=body)
    
    def parse_return_statement(self) -> ReturnStatement:
        """Parse return statement"""
        self.expect(TokenType.RETURN)
        
        value = None
        if not self.match(TokenType.SEMICOLON):
            value = self.parse_expression()
        
        self.expect(TokenType.SEMICOLON)
        
        return ReturnStatement(value=value)
    
    def parse_block(self) -> Block:
        """Parse a block of statements: { statements }"""
        self.expect(TokenType.LBRACE)
        
        statements = []
        while not self.match(TokenType.RBRACE):
            if self.match(TokenType.EOF):
                raise ParserError("Unexpected EOF, expected }")
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)
        
        self.expect(TokenType.RBRACE)
        
        return Block(statements=statements)
    
    def parse_expression_statement(self) -> ExpressionStatement:
        """Parse expression followed by semicolon"""
        expr = self.parse_expression()
        self.expect(TokenType.SEMICOLON)
        return ExpressionStatement(expression=expr)
    
    def parse_expression(self) -> Expression:
        """Parse assignment or comparison expression"""
        return self.parse_assignment()
    
    def parse_assignment(self) -> Expression:
        """Parse assignment: var = expr"""
        expr = self.parse_logical_or()
        
        if self.match(TokenType.ASSIGN):
            if not isinstance(expr, Identifier):
                raise ParserError("Invalid assignment target")
            self.advance()
            value = self.parse_assignment()
            return Assignment(variable=expr.name, value=value)
        
        return expr
    
    def parse_logical_or(self) -> Expression:
        """Parse logical OR (currently not implemented, delegates to next level)"""
        return self.parse_logical_and()
    
    def parse_logical_and(self) -> Expression:
        """Parse logical AND (currently not implemented, delegates to next level)"""
        return self.parse_comparison()
    
    def parse_comparison(self) -> Expression:
        """Parse comparison: ==, !=, <, <=, >, >="""
        left = self.parse_additive()
        
        while self.match(TokenType.EQ, TokenType.NE, TokenType.LT, TokenType.LE, TokenType.GT, TokenType.GE):
            op_token = self.advance()
            right = self.parse_additive()
            left = BinaryOp(left=left, operator=op_token.value, right=right)
        
        return left
    
    def parse_additive(self) -> Expression:
        """Parse addition and subtraction: +, -"""
        left = self.parse_multiplicative()
        
        while self.match(TokenType.PLUS, TokenType.MINUS):
            op_token = self.advance()
            right = self.parse_multiplicative()
            left = BinaryOp(left=left, operator=op_token.value, right=right)
        
        return left
    
    def parse_multiplicative(self) -> Expression:
        """Parse multiplication, division, modulo: *, /, %"""
        left = self.parse_unary()
        
        while self.match(TokenType.MULTIPLY, TokenType.DIVIDE, TokenType.MODULO):
            op_token = self.advance()
            right = self.parse_unary()
            left = BinaryOp(left=left, operator=op_token.value, right=right)
        
        return left
    
    def parse_unary(self) -> Expression:
        """Parse unary operations: -, +"""
        if self.match(TokenType.MINUS, TokenType.PLUS):
            op_token = self.advance()
            expr = self.parse_unary()
            return UnaryOp(operator=op_token.value, operand=expr)
        
        return self.parse_primary()
    
    def parse_primary(self) -> Expression:
        """Parse primary expressions: literals, identifiers, function calls, parenthesized expressions"""
        
        # Numbers
        if self.match(TokenType.NUMBER):
            token = self.advance()
            return NumberLiteral(value=token.value)
        
        # Strings
        if self.match(TokenType.STRING):
            token = self.advance()
            return StringLiteral(value=token.value)
        
        # Identifiers and function calls
        if self.match(TokenType.IDENTIFIER):
            token = self.advance()
            name = token.value
            
            # Check for function call
            if self.match(TokenType.LPAREN):
                self.advance()
                arguments = []
                
                while not self.match(TokenType.RPAREN):
                    arguments.append(self.parse_expression())
                    if self.match(TokenType.COMMA):
                        self.advance()
                
                self.expect(TokenType.RPAREN)
                return FunctionCall(function_name=name, arguments=arguments)
            
            # Just an identifier
            return Identifier(name=name)
        
        # Built-in function: print
        if self.match(TokenType.PRINT):
            self.advance()
            self.expect(TokenType.LPAREN)
            arguments = []
            
            while not self.match(TokenType.RPAREN):
                arguments.append(self.parse_expression())
                if self.match(TokenType.COMMA):
                    self.advance()
            
            self.expect(TokenType.RPAREN)
            return FunctionCall(function_name='print', arguments=arguments)
        
        # Parenthesized expression
        if self.match(TokenType.LPAREN):
            self.advance()
            expr = self.parse_expression()
            self.expect(TokenType.RPAREN)
            return expr
        
        raise ParserError(
            f"Unexpected token: {self.current_token().type.name if self.current_token() else 'EOF'}"
        )
    
    def parse_import_statement(self) -> ImportStatement:
        """Parse import statement: import module [as alias] or from module import name"""
        if self.match(TokenType.FROM):
            # from module import name
            self.advance()
            module_name_token = self.expect(TokenType.IDENTIFIER)
            module_name = module_name_token.value
            
            self.expect(TokenType.IMPORT)
            specific_token = self.expect(TokenType.IDENTIFIER)
            specific_import = specific_token.value
            
            alias = None
            if self.match(TokenType.AS):
                self.advance()
                alias_token = self.expect(TokenType.IDENTIFIER)
                alias = alias_token.value
            
            self.expect(TokenType.SEMICOLON)
            return ImportStatement(module_name=module_name, specific_import=specific_import, alias=alias)
        else:
            # import module [as alias]
            self.expect(TokenType.IMPORT)
            module_token = self.expect(TokenType.IDENTIFIER)
            module_name = module_token.value
            
            alias = None
            if self.match(TokenType.AS):
                self.advance()
                alias_token = self.expect(TokenType.IDENTIFIER)
                alias = alias_token.value
            
            self.expect(TokenType.SEMICOLON)
            return ImportStatement(module_name=module_name, alias=alias)
    
    def parse_try_statement(self) -> TryStatement:
        """Parse try-catch statement: try { } catch (Exception e) { }"""
        self.expect(TokenType.TRY)
        
        try_block = self.parse_block()
        
        catch_blocks = []
        while self.match(TokenType.CATCH):
            self.advance()
            self.expect(TokenType.LPAREN)
            
            exception_type_token = self.expect(TokenType.IDENTIFIER)
            exception_type = exception_type_token.value
            
            exception_var_token = self.expect(TokenType.IDENTIFIER)
            exception_var = exception_var_token.value
            
            self.expect(TokenType.RPAREN)
            
            catch_body = self.parse_block()
            
            catch_blocks.append(CatchBlock(
                exception_type=exception_type,
                exception_var=exception_var,
                body=catch_body
            ))
        
        if not catch_blocks:
            raise ParserError("Try statement must have at least one catch block")
        
        return TryStatement(try_block=try_block, catch_blocks=catch_blocks)
    
    def parse_throw_statement(self) -> ThrowStatement:
        """Parse throw statement: throw new Exception(message)"""
        self.expect(TokenType.THROW)
        
        exception = self.parse_expression()
        
        self.expect(TokenType.SEMICOLON)
        
        return ThrowStatement(exception=exception)


class ParserError(Exception):
    """Exception raised for parsing errors"""
    pass

