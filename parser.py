from typing import List, Tuple, Optional, Any
from tokens_and_cases import Token
import ast_nodes as ast


SYNC_SET = {"SEMI", "EOL", "RBRACE", "EOF"}

class ParseError:
    def __init__(self, msg: str, line: int, col: int):
        self.msg = msg
        self.line = line
        self.col = col
    def __str__(self):
        return f"{self.msg} @ {self.line}:{self.col}"

class Parser:
    def __init__(self, tokens: List[Token]):
        
        self.tokens = tokens[:] + [Token("EOF", "", tokens[-1].line if tokens else 1, tokens[-1].col+1 if tokens else 1)]
        self.i = 0
        self.errors: List[ParseError] = []
    @property
    def cur(self) -> Token:
        return self.tokens[self.i]
    def advance(self):
        if self.i < len(self.tokens)-1:
            self.i += 1
    def check(self, ttype: str) -> bool:
        return self.cur.type == ttype
    
    def error(self, msg: str, tok: Optional[Token] = None):
        t = tok if tok is not None else self.cur
        self.errors.append(ParseError(msg, t.line, t.col))
    def expect(self, ttype: str, desc: Optional[str] = None) -> bool:
        if self.check(ttype):
            return True
        found = self.cur.lex if self.cur.lex else self.cur.type
        if desc:
            self.error(f"Esperado '{desc}' (encontrado '{found}')", self.cur)
        else:
            self.error(f"Esperado '{ttype}' (encontrado '{found}')", self.cur)
        return False
    def expect_any(self, types: List[str], desc: str) -> Optional[str]:
        if self.cur.type in types:
            return self.cur.type
        found = self.cur.lex if self.cur.lex else self.cur.type
        self.error(f"Esperado um de: {desc} (encontrado '{found}')", self.cur)
        return None
    def sync_panic(self):
        
        while self.cur.type not in SYNC_SET and self.cur.type != "EOF":
            self.advance()
        if self.cur.type in ("SEMI","RBRACE"):
            self.advance()
    
    def parse_line(self) -> Tuple[List[Any], List[ParseError]]:
        stmts = []
        
        if self.check("EOL"):
            
            return stmts, self.errors
        while not self.check("EOL") and not self.check("EOF"):
            try:
                s = self.parse_stmt()
                if s is not None:
                    stmts.append(s)
            except Exception:
                
                self.sync_panic()
            
            if self.check("SEMI"):
                self.advance()
                
                continue
            else:
                
                pass
        
        if self.check("EOL"):
            self.advance()
        return stmts, self.errors

    def parse_program(self) -> Tuple[ast.Program, List[ParseError]]:
        body = []
        while not self.check("EOF"):
            stmts, _ = self.parse_line()
            body.extend(stmts)
        return ast.Program(body), self.errors

    
    def parse_stmt(self) -> Optional[Any]:
        if self.check("LET"):
            return self.parse_let()
        if self.check("IF"):
            return self.parse_if()
        if self.check("WHILE"):
            return self.parse_while()
        if self.check("RETURN"):
            return self.parse_return()
        if self.check("LBRACE"):
            return self.parse_block()
        
        if self.check("ID"):
            
            tok = self.cur
            self.advance()
            if self.check("EQUAL"):
                
                self.advance()
                val = self.parse_expr()
                return ast.Assign(target=ast.Var(tok.lex, tok.line, tok.col), value=val, line=tok.line, col=tok.col)
            else:
                
                self.i -= 1
                expr = self.parse_expr()
                return expr
        
        
        if self.cur.type in ("NUM","TRUE","FALSE","LPAREN","ID"):
            return self.parse_expr()
        
        self.error("Esperado número, 'true', 'false', identificador, '('", self.cur)
        self.sync_panic()
        return None

    def parse_let(self) -> Optional[Any]:
        t = self.cur
        
        self.advance()
        if not self.expect("ID"):
            self.sync_panic()
            return None
        name_tok = self.cur
        self.advance()
        if not self.expect("EQUAL", "="):
            self.sync_panic()
            return None
        self.advance()
        init = self.parse_expr()
        return ast.Let(lhs=ast.Var(name_tok.lex, name_tok.line, name_tok.col), init=init, line=t.line, col=t.col)

    def parse_if(self) -> Optional[Any]:
        t = self.cur
        self.advance()
        if not self.expect("LPAREN", "("):
            self.sync_panic()
            return None
        self.advance()
        test = self.parse_expr()
        if not self.expect("RPAREN", ")"):
            
            self.sync_panic()
        else:
            self.advance()
        then = self.parse_block()
        otherwise = None
        if self.check("ELSE"):
            self.advance()
            
            if self.check("LBRACE"):
                otherwise = self.parse_block()
            else:
                otherwise = self.parse_stmt()
        return ast.If(test=test, then=then, otherwise=otherwise, line=t.line, col=t.col)

    def parse_while(self) -> Optional[Any]:
        t = self.cur
        self.advance()
        if not self.expect("LPAREN", "("):
            self.sync_panic()
            return None
        self.advance()
        test = self.parse_expr()
        if not self.expect("RPAREN", ")"):
            self.sync_panic()
        else:
            self.advance()
        body = self.parse_block()
        return ast.While(test=test, body=body, line=t.line, col=t.col)

    def parse_return(self) -> Any:
        t = self.cur
        self.advance()
        if self.cur.type in ("SEMI","EOL","EOF"):
            return ast.Return(value=None, line=t.line, col=t.col)
        v = self.parse_expr()
        return ast.Return(value=v, line=t.line, col=t.col)

    def parse_block(self) -> Any:
        if self.check("LBRACE"):
            t = self.cur
            self.advance()
            stmts = []
            while not self.check("RBRACE") and not self.check("EOF"):
                s = self.parse_stmt()
                if s is not None:
                    stmts.append(s)
                if self.check("SEMI"):
                    self.advance()
            if not self.expect("RBRACE", "}"):
                self.sync_panic()
            else:
                self.advance()
            return ast.Block(body=stmts, line=t.line, col=t.col)
        else:
            
            s = self.parse_stmt()
            return ast.Block(body=[s] if s is not None else [], line=self.cur.line, col=self.cur.col)

    
    def parse_expr(self):
        return self.parse_or()

    def parse_or(self):
        left = self.parse_and()
        while self.check("OR") or (self.check("PIPE") and False):
            op_tok = self.cur
            self.advance()
            right = self.parse_and()
            left = ast.BinOp(op="||", left=left, right=right, line=op_tok.line, col=op_tok.col)
        return left

    def parse_and(self):
        left = self.parse_equality()
        while self.check("AND"):
            op_tok = self.cur
            self.advance()
            right = self.parse_equality()
            left = ast.BinOp(op="&&", left=left, right=right, line=op_tok.line, col=op_tok.col)
        return left

    def parse_equality(self):
        left = self.parse_relational()
        while self.check("EQ") or self.check("NE"):
            op_tok = self.cur
            op = "==" if self.check("EQ") else "!="
            self.advance()
            right = self.parse_relational()
            left = ast.BinOp(op=op, left=left, right=right, line=op_tok.line, col=op_tok.col)
        return left

    def parse_relational(self):
        left = self.parse_add()
        while self.check("LT") or self.check("LE") or self.check("GT") or self.check("GE"):
            op_tok = self.cur
            if self.check("LT"):
                op = "<"
            elif self.check("LE"):
                op = "<="
            elif self.check("GT"):
                op = ">"
            else:
                op = ">="
            self.advance()
            right = self.parse_add()
            left = ast.BinOp(op=op, left=left, right=right, line=op_tok.line, col=op_tok.col)
        return left

    def parse_add(self):
        left = self.parse_mul()
        while self.check("PLUS") or self.check("MINUS"):
            op_tok = self.cur
            op = "+" if self.check("PLUS") else "-"
            self.advance()
            right = self.parse_mul()
            left = ast.BinOp(op=op, left=left, right=right, line=op_tok.line, col=op_tok.col)
        return left

    def parse_mul(self):
        left = self.parse_postfix()
        while self.check("STAR") or self.check("SLASH"):
            op_tok = self.cur
            op = "*" if self.check("STAR") else "/"
            self.advance()
            right = self.parse_postfix()
            left = ast.BinOp(op=op, left=left, right=right, line=op_tok.line, col=op_tok.col)
        return left

    def parse_postfix(self):
        node = self.parse_primary()
        while True:
            if self.check("LPAREN"):
                
                t = self.cur
                self.advance()
                args = []
                if not self.check("RPAREN"):
                    args.append(self.parse_expr())
                    while self.check("COMMA"):
                        self.advance()
                        args.append(self.parse_expr())
                if not self.expect("RPAREN", ")"):
                    self.sync_panic()
                else:
                    self.advance()
                node = ast.Call(callee=node, args=args, line=t.line, col=t.col)
                continue
            if self.check("LBRACK"):
                t = self.cur
                self.advance()
                idx = self.parse_expr()
                if not self.expect("RBRACK", "]"):
                    self.sync_panic()
                else:
                    self.advance()
                node = ast.Index(target=node, index=idx, line=t.line, col=t.col)
                continue
            break
        return node

    def parse_primary(self):
        t = self.cur
        if self.check("NUM"):
            self.advance()
            return ast.Num(value=t.lex, line=t.line, col=t.col)
        if self.check("TRUE"):
            self.advance()
            return ast.Bool(value=True, line=t.line, col=t.col)
        if self.check("FALSE"):
            self.advance()
            return ast.Bool(value=False, line=t.line, col=t.col)
        if self.check("ID"):
            self.advance()
            return ast.Var(name=t.lex, line=t.line, col=t.col)
        if self.check("LPAREN"):
            self.advance()
            expr = self.parse_expr()
            if not self.expect("RPAREN", ")"):
                self.sync_panic()
            else:
                self.advance()
            return expr
        
        self.error("Esperado número, 'true', 'false', identificador, '('", t)
        
        
        self.advance()
        return ast.Num(value="0", line=t.line, col=t.col)

def parse(tokens: List[Token]) -> Tuple[Any, List[ParseError]]:
    p = Parser(tokens)
    prog, errors = p.parse_program()
    return prog, errors
