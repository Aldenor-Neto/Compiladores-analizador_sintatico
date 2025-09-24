from dataclasses import dataclass
from typing import List

@dataclass
class Token:
    type: str
    lex: str
    line: int
    col: int


tokens1 = [
    Token("LET","let",1,1),
    Token("ID","y",1,5),
    Token("EQUAL","=",1,7),
    Token("NUM","1",1,9),
    Token("PLUS","+",1,11),
    Token("NUM","3",1,13),
    Token("SEMI",";",1,14),
    Token("EOL","",1,15)
]
desc1 = "Atribuição simples com soma"

tokens2 = [
    Token("NUM","2",1,1),
    Token("STAR","*",1,3),
    Token("LPAREN","(",1,5),
    Token("NUM","3",1,6),
    Token("PLUS","+",1,8),
    Token("NUM","4",1,10),
    Token("RPAREN",")",1,11),
    Token("SEMI",";",1,12),
    Token("EOL","",1,13)
]
desc2 = "Expressão aritmética com parênteses"

tokens3 = [
    Token("LET","let",1,1),
    Token("ID","x",1,5),
    Token("EQUAL","=",1,7),
    Token("NUM","5",1,9),
    Token("SEMI",";",1,10),
    Token("ID","x",1,12),
    Token("SLASH","/",1,14),
    Token("NUM","2",1,16),
    Token("EOL","",1,17)
]
desc3 = "Duas instruções na mesma linha (let e depois expressão)"

tokens4 = [
    Token("IF","if",1,1),
    Token("LPAREN","(",1,3),
    Token("ID","x",1,4),
    Token("LT","<",1,6),
    Token("NUM","10",1,9),
    Token("AND","&&",1,11),
    Token("ID","y",1,14),
    Token("NE","!=",1,16),
    Token("NUM","0",1,19),
    Token("RPAREN",")",1,20),
    Token("LBRACE","{",1,22),
    Token("ID","x",1,24),
    Token("EQUAL","=",1,26),
    Token("ID","x",1,28),
    Token("PLUS","+",1,30),
    Token("NUM","1",1,32),
    Token("SEMI",";",1,33),
    Token("RBRACE","}",1,35),
    Token("ELSE","else",1,37),
    Token("ID","x",1,42),
    Token("EQUAL","=",1,44),
    Token("NUM","0",1,46),
    Token("SEMI",";",1,47),
    Token("EOL","",1,48)
]
desc4 = "if/else com && e !="

tokens5 = [
    Token("LET","let",1,1),
    Token("ID","z",1,5),
    Token("EQUAL","=",1,7),
    Token("ID","f",1,9),
    Token("LPAREN","(",1,10),
    Token("ID","a",1,11),
    Token("COMMA",",",1,12),
    Token("ID","b",1,14),
    Token("RPAREN",")",1,15),
    Token("LBRACK","[",1,16),
    Token("ID","i",1,17),
    Token("RBRACK","]",1,18),
    Token("STAR","*",1,20),
    Token("ID","g",1,22),
    Token("LPAREN","(",1,23),
    Token("RPAREN",")",1,24),
    Token("SEMI",";",1,25),
    Token("EOL","",1,26)
]
desc5 = "Chamada e indexação (sem unário)"


tokens6 = [
    Token("LET","let",1,1),
    Token("ID","z",1,5),

    Token("NUM","7",1,9),
    Token("SEMI",";",1,10),
    Token("EOL","",1,11)
]
desc6 = "ERRO: faltou '=' na atribuição"

tokens7 = [
    Token("NUM","1",1,1),
    Token("PLUS","+",1,3),
    Token("LPAREN","(",1,5),
    Token("NUM","2",1,6),
    Token("STAR","*",1,8),
    Token("NUM","3",1,10),

    Token("SEMI",";",1,11),
    Token("EOL","",1,12)
]
desc7 = "ERRO: parêntese aberto sem fechar com ')'"

tokens8 = [
    Token("ELSE","else",1,1),
    Token("ID","x",1,6),
    Token("EQUAL","=",1,8),
    Token("NUM","1",1,10),
    Token("SEMI",";",1,11),
    Token("EOL","",1,12)
]
desc8 = "ERRO: 'else' sem 'if' correspondente"

tokens9 = [
    Token("WHILE","while",1,1),
    Token("LPAREN","(",1,7),
    Token("ID","x",1,8),
    Token("LT","<",1,10),
    Token("NUM","5",1,12),

    Token("LBRACE","{",1,14),
    Token("ID","x",1,16),
    Token("EQUAL","=",1,18),
    Token("ID","x",1,20),
    Token("PLUS","+",1,22),
    Token("NUM","1",1,24),
    Token("SEMI",";",1,25),
    Token("RBRACE","}",1,27),
    Token("EOL","",1,28)
]
desc9 = "ERRO: while sem fechar ')' da condição"

tokens10 = [
    Token("LET","let",1,1),
    Token("ID","a",1,5),
    Token("EQUAL","=",1,7),
    Token("ID","arr",1,9),
    Token("LBRACK","[",1,12),
    Token("NUM","1",1,13),
    Token("PLUS","+",1,15),
    Token("NUM","2",1,17),

    Token("SEMI",";",1,18),
    Token("EOL","",1,19)
]
desc10 = "ERRO: indexação sem ']'"

tokens11 = [
    Token("LET","let",1,1),
    Token("ID","a",1,5),

    Token("NUM","1",1,7),
    Token("SEMI",";",1,8),

    Token("ID","x",1,10),
    Token("EQUAL","=",1,12),

    Token("SEMI",";",1,13),

    Token("ID","y",1,15),
    Token("EQUAL","=",1,17),
    Token("NUM","3",1,19),
    Token("SEMI",";",1,20),
    Token("EOL","",1,21),
]
desc11 = "Dois erros, mas parser continua e aceita último stmt válido"

CASES = [
    ("case1_let_y",            desc1,  tokens1),
    ("case2_expr_paren",       desc2,  tokens2),
    ("case3_two_stmts",        desc3,  tokens3),
    ("case4_if_else_logic",    desc4,  tokens4),
    ("case5_call_index",       desc5,  tokens5),
    ("case6_missing_equal",    desc6,  tokens6),
    ("case7_missing_rparen",   desc7,  tokens7),
    ("case8_lonely_else",      desc8,  tokens8),
    ("case9_while_rparen",     desc9,  tokens9),
    ("case10_missing_rbrack",  desc10, tokens10),
    ("case11_two_errors_same_line", desc11, tokens11),
]
