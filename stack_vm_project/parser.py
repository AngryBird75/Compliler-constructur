from lexer import Token

# ---------- AST Nodes ----------
class Node: pass
class Num(Node):
    def __init__(self,value): self.value=value
    def __repr__(self): return f"Num({self.value})"
class Var(Node):
    def __init__(self,name): self.name=name
    def __repr__(self): return f"Var({self.name})"
class BinOp(Node):
    def __init__(self,left,op,right): self.left=left; self.op=op; self.right=right
    def __repr__(self): return f"BinOp({self.left},{self.op},{self.right})"
class Assign(Node):
    def __init__(self,var,expr): self.var=var; self.expr=expr
    def __repr__(self): return f"Assign({self.var},{self.expr})"
class Print(Node):
    def __init__(self,expr): self.expr=expr
    def __repr__(self): return f"Print({self.expr})"

# ---------- Parser ----------
class Parser:
    def __init__(self,tokens):
        self.tokens=tokens
        self.pos=0

    def current(self):
        return self.tokens[self.pos] if self.pos<len(self.tokens) else Token('EOF','')

    def eat(self,type_):
        if self.current().type==type_: self.pos+=1
        else: raise Exception(f"[Parser Error] Expected {type_}, got {self.current().type}")

    # ---------- Expression Parsing ----------
    def factor(self):
        tok=self.current()
        if tok.type=='NUMBER':
            self.eat('NUMBER')
            return Num(tok.value)
        elif tok.type=='CHAR':
            self.eat('CHAR')
            return Num(tok.value)
        elif tok.type=='STRING':
            self.eat('STRING')
            return Num(tok.value)
        elif tok.type=='BOOL':
            self.eat('BOOL')
            return Num(tok.value)
        elif tok.type=='ID':
            self.eat('ID')
            return Var(tok.value)
        elif tok.type=='LPAREN':
            self.eat('LPAREN')
            node=self.expr()
            self.eat('RPAREN')
            return node
        else:
            # Skip unknown token safely
            self.pos+=1
            return None

    def term(self):
        node=self.factor()
        while self.current().type in ('MUL','DIV','MOD'):
            op=self.current().type; self.eat(op)
            right=self.factor()
            if right:
                node=BinOp(node,op,right)
        return node

    def expr(self):
        node=self.term()
        while self.current().type in ('PLUS','MINUS'):
            op=self.current().type; self.eat(op)
            right=self.term()
            if right:
                node=BinOp(node,op,right)
        return node

    # ---------- Statements ----------
    def statement(self):
        tok=self.current()
        # Variable declaration
        if tok.type=='KEYWORD' and tok.value in ('int','float','double','char','bool'):
            self.eat('KEYWORD')
            if self.current().type!='ID':
                self.pos+=1; return None
            var_name=self.current().value; self.eat('ID')
            if self.current().type=='ASSIGN':
                self.eat('ASSIGN')
                expr=self.expr()
                if self.current().type=='SEMICOLON': self.eat('SEMICOLON')
                return Assign(var_name,expr)
            else:
                # int x; declaration without assignment
                if self.current().type=='SEMICOLON': self.eat('SEMICOLON')
                return Assign(var_name,None)

        # Assignment: x = expr;
        elif tok.type=='ID':
            var_name=tok.value; self.eat('ID')
            if self.current().type=='ASSIGN':
                self.eat('ASSIGN')
                expr=self.expr()
                if self.current().type=='SEMICOLON': self.eat('SEMICOLON')
                return Assign(var_name,expr)
            else:
                # Skip unknown/unsupported token
                while self.current().type!='SEMICOLON' and self.current().type!='EOF': self.pos+=1
                if self.current().type=='SEMICOLON': self.eat('SEMICOLON')
                return None

        # Print (skip std::cout safely)
        elif tok.type=='ID' and tok.value=='std':
            while self.current().type!='SEMICOLON' and self.current().type!='EOF': self.pos+=1
            if self.current().type=='SEMICOLON': self.eat('SEMICOLON')
            return Print(None)

        else:
            self.pos+=1
            return None

    def parse(self):
        ast=[]
        while self.pos<len(self.tokens):
            stmt=self.statement()
            if stmt: ast.append(stmt)
        return ast
