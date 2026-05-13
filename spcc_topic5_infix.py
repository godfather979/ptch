class InfixConverter:
    def __init__(self):
        self.prec  = {'+':1, '-':1, '*':2, '/':2, '^':3}
        self.assoc = {'+':'L', '-':'L', '*':'L', '/':'L', '^':'R'}
        self.expr = ''
        self.tokens = []
        self.postfix = []
        self.quads = []
        self.triples = []

    def read_input(self):
        self.expr = input("Enter infix expression: ").strip()

    def tokenize(self):
        i = 0
        expr = self.expr.replace(' ', '')
        while i < len(expr):
            if expr[i].isalnum():
                t = ''
                while i < len(expr) and expr[i].isalnum():
                    t += expr[i]; i += 1
                self.tokens.append(t)
            else:
                self.tokens.append(expr[i]); i += 1

    def is_operand(self, tok):
        return tok not in self.prec and tok not in ('(', ')')

    def to_postfix(self):
        stack = []
        for tok in self.tokens:
            if self.is_operand(tok):
                self.postfix.append(tok)
            elif tok == '(':
                stack.append(tok)
            elif tok == ')':
                while stack and stack[-1] != '(':
                    self.postfix.append(stack.pop())
                stack.pop()
            else:
                while (stack and stack[-1] != '(' and stack[-1] in self.prec and
                      (self.prec[stack[-1]] > self.prec[tok] or
                      (self.prec[stack[-1]] == self.prec[tok] and self.assoc[tok] == 'L'))):
                    self.postfix.append(stack.pop())
                stack.append(tok)
        while stack:
            self.postfix.append(stack.pop())

    def gen_quadruples(self):
        stack, tmp = [], 0
        for tok in self.postfix:
            if self.is_operand(tok):
                stack.append(tok)
            else:
                b, a = stack.pop(), stack.pop()
                tmp += 1
                t = f't{tmp}'
                self.quads.append((tok, a, b, t))
                stack.append(t)

    def gen_triples(self):
        stack, tmp = [], 0
        for tok in self.postfix:
            if self.is_operand(tok):
                stack.append(tok)
            else:
                b, a = stack.pop(), stack.pop()
                tmp += 1
                def ref(x):
                    return f'({int(x[1:])-1})' if (x.startswith('t') and x[1:].isdigit()) else x
                self.triples.append((tok, ref(a), ref(b)))
                stack.append(f't{tmp}')

    def display(self):
        print("\nPostfix:", ' '.join(self.postfix))

        print(f"\n{'#':<5}{'op':<6}{'arg1':<10}{'arg2':<10}{'result'}")
        print('-' * 38)
        for i, (op, a1, a2, res) in enumerate(self.quads):
            print(f"{i:<5}{op:<6}{a1:<10}{a2:<10}{res}")

        print(f"\n{'#':<8}{'op':<6}{'arg1':<10}{'arg2'}")
        print('-' * 30)
        for i, (op, a1, a2) in enumerate(self.triples):
            print(f"({i}){'':<5}{op:<6}{a1:<10}{a2}")


def main():
    ic = InfixConverter()
    ic.read_input()
    ic.tokenize()
    ic.to_postfix()
    ic.gen_quadruples()
    ic.gen_triples()
    ic.display()


if __name__ == '__main__':
    main()
