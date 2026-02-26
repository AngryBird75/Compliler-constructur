# codegen.py
from parser import Assign, BinOp, Num, Var, Print

class CodeGen:
    def __init__(self):
        self.code = []

    def generate(self, node):
        if isinstance(node, Num):
            self.code.append(f"PUSH {node.value}")

        elif isinstance(node, Var):
            self.code.append(f"LOAD {node.name}")

        elif isinstance(node, BinOp):
            self.generate(node.left)
            self.generate(node.right)
            if node.op == "PLUS": self.code.append("ADD")
            elif node.op == "MINUS": self.code.append("SUB")
            elif node.op == "MUL": self.code.append("MUL")
            elif node.op == "DIV": self.code.append("DIV")
            elif node.op == "MOD": self.code.append("MOD")

        elif isinstance(node, Assign):
            if node.expr:
                self.generate(node.expr)
                self.code.append(f"STORE {node.var}")
            else:
                # variable declared without assignment
                self.code.append(f"PUSH 0")
                self.code.append(f"STORE {node.var}")

        elif isinstance(node, Print):
            if node.expr:
                # If expr is Var or BinOp
                if isinstance(node.expr, list):
                    for v in node.expr:
                        self.generate(v)
                        self.code.append("PRINT")
                else:
                    self.generate(node.expr)
                    self.code.append("PRINT")
            else:
                # skipped std::cout, do nothing
                pass

    def generate_all(self, nodes):
        for n in nodes:
            self.generate(n)
        return self.code
