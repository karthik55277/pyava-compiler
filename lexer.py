"""
Lexical Analyzer (Lexer) for pyava compiler
Converts source code into a stream of tokens
"""

from token_definitions import Token, TokenType, KeywordMap
from typing import List, Optional
import re


class Lexer:
    """
    Lexical analyzer that tokenizes pyava source code
    """
    
    def __init__(self, source_code: str):
        """
        Initialize the lexer with source code
        
        Args:
            source_code: The pyava source code to tokenize
        """
        self.source = source_code
        self.position = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []
    
    def current_char(self) -> Optional[str]:
        """Get the current character without advancing"""
        if self.position >= len(self.source):
            return None
        return self.source[self.position]
    
    def peek_char(self, offset: int = 1) -> Optional[str]:
        """Look ahead at a character without advancing"""
        pos = self.position + offset
        if pos >= len(self.source):
            return None
        return self.source[pos]
    
    def advance(self) -> Optional[str]:
        """Consume and return the current character"""
        if self.position >= len(self.source):
            return None
        
        char = self.source[self.position]
        self.position += 1
        
        if char == '\n':
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        
        return char
    
    def skip_whitespace(self):
        """Skip whitespace characters (except newlines)"""
        while self.current_char() and self.current_char() in ' \t\r':
            self.advance()
    
    def skip_comment(self):
        """Skip single-line comments starting with //"""
        if self.current_char() == '/' and self.peek_char() == '/':
            while self.current_char() and self.current_char() != '\n':
                self.advance()
    
    def read_number(self) -> Token:
        """Read an integer or floating-point number"""
        start_line = self.line
        start_col = self.column
        num_str = ''
        
        # Read digits
        while self.current_char() and self.current_char().isdigit():
            num_str += self.advance()
        
        # Check for decimal point
        if self.current_char() == '.' and self.peek_char() and self.peek_char().isdigit():
            num_str += self.advance()  # consume the dot
            while self.current_char() and self.current_char().isdigit():
                num_str += self.advance()
            value = float(num_str)
        else:
            value = int(num_str)
        
        return Token(TokenType.NUMBER, value, start_line, start_col)
    
    def read_identifier(self) -> Token:
        """Read an identifier or keyword"""
        start_line = self.line
        start_col = self.column
        identifier = ''
        
        while self.current_char() and (self.current_char().isalnum() or self.current_char() == '_'):
            identifier += self.advance()
        
        # Check if it's a keyword
        if KeywordMap.is_keyword(identifier):
            token_type = KeywordMap.get_token_type(identifier)
        else:
            token_type = TokenType.IDENTIFIER
        
        return Token(token_type, identifier, start_line, start_col)
    
    def read_string(self, quote_char: str) -> Token:
        """Read a string literal"""
        start_line = self.line
        start_col = self.column
        self.advance()  # Skip opening quote
        string_value = ''
        
        while self.current_char() and self.current_char() != quote_char:
            if self.current_char() == '\\':
                self.advance()
                # Handle escape sequences
                if self.current_char() == 'n':
                    string_value += '\n'
                    self.advance()
                elif self.current_char() == 't':
                    string_value += '\t'
                    self.advance()
                elif self.current_char() == '\\':
                    string_value += '\\'
                    self.advance()
                elif self.current_char() == quote_char:
                    string_value += quote_char
                    self.advance()
                else:
                    string_value += self.advance()
            else:
                string_value += self.advance()
        
        if self.current_char() == quote_char:
            self.advance()  # Skip closing quote
        else:
            raise LexerError(f"Unterminated string at line {start_line}, column {start_col}")
        
        return Token(TokenType.STRING, string_value, start_line, start_col)
    
    def tokenize(self) -> List[Token]:
        """
        Tokenize the entire source code
        Returns a list of tokens
        """
        while self.position < len(self.source):
            self.skip_whitespace()
            
            # Handle comments
            if self.current_char() == '/' and self.peek_char() == '/':
                self.skip_comment()
                continue
            
            char = self.current_char()
            
            if char is None:
                break
            
            line = self.line
            col = self.column
            
            # Numbers
            if char.isdigit():
                self.tokens.append(self.read_number())
            
            # Identifiers and keywords
            elif char.isalpha() or char == '_':
                self.tokens.append(self.read_identifier())
            
            # Strings
            elif char in ('"', "'"):
                self.tokens.append(self.read_string(char))
            
            # Operators and delimiters
            elif char == '+':
                self.advance()
                self.tokens.append(Token(TokenType.PLUS, '+', line, col))
            
            elif char == '-':
                self.advance()
                self.tokens.append(Token(TokenType.MINUS, '-', line, col))
            
            elif char == '*':
                self.advance()
                self.tokens.append(Token(TokenType.MULTIPLY, '*', line, col))
            
            elif char == '/':
                self.advance()
                self.tokens.append(Token(TokenType.DIVIDE, '/', line, col))
            
            elif char == '%':
                self.advance()
                self.tokens.append(Token(TokenType.MODULO, '%', line, col))
            
            elif char == '=':
                self.advance()
                if self.current_char() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.EQ, '==', line, col))
                else:
                    self.tokens.append(Token(TokenType.ASSIGN, '=', line, col))
            
            elif char == '!':
                self.advance()
                if self.current_char() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.NE, '!=', line, col))
                else:
                    raise LexerError(f"Unexpected character '!' at line {line}, column {col}")
            
            elif char == '<':
                self.advance()
                if self.current_char() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.LE, '<=', line, col))
                else:
                    self.tokens.append(Token(TokenType.LT, '<', line, col))
            
            elif char == '>':
                self.advance()
                if self.current_char() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.GE, '>=', line, col))
                else:
                    self.tokens.append(Token(TokenType.GT, '>', line, col))
            
            elif char == '(':
                self.advance()
                self.tokens.append(Token(TokenType.LPAREN, '(', line, col))
            
            elif char == ')':
                self.advance()
                self.tokens.append(Token(TokenType.RPAREN, ')', line, col))
            
            elif char == '{':
                self.advance()
                self.tokens.append(Token(TokenType.LBRACE, '{', line, col))
            
            elif char == '}':
                self.advance()
                self.tokens.append(Token(TokenType.RBRACE, '}', line, col))
            
            elif char == '[':
                self.advance()
                self.tokens.append(Token(TokenType.LBRACKET, '[', line, col))
            
            elif char == ']':
                self.advance()
                self.tokens.append(Token(TokenType.RBRACKET, ']', line, col))
            
            elif char == ';':
                self.advance()
                self.tokens.append(Token(TokenType.SEMICOLON, ';', line, col))
            
            elif char == ',':
                self.advance()
                self.tokens.append(Token(TokenType.COMMA, ',', line, col))
            
            elif char == ':':
                self.advance()
                self.tokens.append(Token(TokenType.COLON, ':', line, col))
            
            elif char == '\n':
                self.advance()
                # Newlines are skipped (semicolons required like Java)
            
            else:
                raise LexerError(f"Unexpected character '{char}' at line {line}, column {col}")
        
        # Add EOF token
        self.tokens.append(Token(TokenType.EOF, None, self.line, self.column))
        return self.tokens


class LexerError(Exception):
    """Exception raised for lexical analysis errors"""
    pass

