"""
Token definitions for pyava compiler
Defines all token types used in the lexical analysis phase
"""

from enum import Enum, auto
from dataclasses import dataclass
from typing import Any


class TokenType(Enum):
    """Enumeration of all token types in pyava"""
    
    # Literals
    NUMBER = auto()      # Integer and float literals
    IDENTIFIER = auto()  # Variable and function names
    STRING = auto()      # String literals
    
    # Keywords
    IF = auto()
    ELSE = auto()
    WHILE = auto()
    FOR = auto()
    DEF = auto()
    RETURN = auto()
    PRINT = auto()
    INT = auto()
    FLOAT = auto()
    STRING_TYPE = auto()  # For type declarations
    
    # Error Handling
    TRY = auto()
    CATCH = auto()
    THROW = auto()
    
    # Imports
    IMPORT = auto()
    FROM = auto()
    AS = auto()
    
    # Operators
    PLUS = auto()        # +
    MINUS = auto()       # -
    MULTIPLY = auto()    # *
    DIVIDE = auto()      # /
    MODULO = auto()      # %
    
    # Comparison operators
    EQ = auto()          # ==
    NE = auto()          # !=
    LT = auto()          # <
    LE = auto()          # <=
    GT = auto()          # >
    GE = auto()          # >=
    
    # Assignment
    ASSIGN = auto()      # =
    
    # Delimiters
    LPAREN = auto()      # (
    RPAREN = auto()      # )
    LBRACE = auto()      # {
    RBRACE = auto()      # }
    LBRACKET = auto()    # [
    RBRACKET = auto()    # ]
    
    # Punctuation
    SEMICOLON = auto()   # ;
    COMMA = auto()       # ,
    COLON = auto()       # :
    
    # Special
    EOF = auto()
    NEWLINE = auto()


class KeywordMap:
    """Mapping of keyword strings to token types"""
    
    KEYWORDS = {
        'if': TokenType.IF,
        'else': TokenType.ELSE,
        'while': TokenType.WHILE,
        'for': TokenType.FOR,
        'def': TokenType.DEF,
        'return': TokenType.RETURN,
        'print': TokenType.PRINT,
        'int': TokenType.INT,
        'float': TokenType.FLOAT,
        'string': TokenType.STRING_TYPE,
        'try': TokenType.TRY,
        'catch': TokenType.CATCH,
        'throw': TokenType.THROW,
        'import': TokenType.IMPORT,
        'from': TokenType.FROM,
        'as': TokenType.AS,
    }
    
    @staticmethod
    def is_keyword(word: str) -> bool:
        """Check if a word is a keyword"""
        return word in KeywordMap.KEYWORDS
    
    @staticmethod
    def get_token_type(word: str) -> TokenType:
        """Get the token type for a keyword"""
        return KeywordMap.KEYWORDS.get(word, TokenType.IDENTIFIER)


@dataclass
class Token:
    """Represents a single token in the source code"""
    type: TokenType
    value: Any
    line: int
    column: int
    
    def __repr__(self) -> str:
        return f"Token({self.type.name}, {repr(self.value)}, {self.line}, {self.column})"
    
    def __str__(self) -> str:
        return f"{self.type.name}({self.value})"

