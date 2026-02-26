# vm.py
class StackVM:
    def __init__(self):
        self.stack = []
        self.vars = {}

    def run(self, instructions):
        for instr in instructions:
            parts = instr.split()
            op = parts[0]

            if op == "PUSH":
                self.stack.append(int(parts[1]))
            elif op == "LOAD":
                var_name = parts[1]
                self.stack.append(self.vars.get(var_name, 0))
            elif op == "STORE":
                var_name = parts[1]
                self.vars[var_name] = self.stack.pop()
            elif op == "ADD":
                b=self.stack.pop(); a=self.stack.pop(); self.stack.append(a+b)
            elif op == "SUB":
                b=self.stack.pop(); a=self.stack.pop(); self.stack.append(a-b)
            elif op == "MUL":
                b=self.stack.pop(); a=self.stack.pop(); self.stack.append(a*b)
            elif op == "DIV":
                b=self.stack.pop(); a=self.stack.pop(); self.stack.append(a//b)
            elif op == "MOD":
                b=self.stack.pop(); a=self.stack.pop(); self.stack.append(a%b)
            elif op == "PRINT":
                print(self.stack.pop())
            else:
                raise Exception(f"[VM Error] Unknown instruction: {instr}")
