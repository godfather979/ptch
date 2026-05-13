class LeftRecursion:
    def __init__(self):
        self.grammar = {}
        self.order = []

    def read_input(self):
        n = int(input("Enter number of productions: "))
        for i in range(n):
            prod = input(f"Production {i+1} (e.g. E->E+T|T): ").strip()
            lhs, rhs = prod.split('->')
            lhs = lhs.strip()
            self.grammar[lhs] = [r.strip() for r in rhs.split('|')]
            self.order.append(lhs)

    def remove(self):
        new_grammar = {}
        for nt in self.order:
            prods = self.grammar[nt]
            recursive = [p[len(nt):] for p in prods if p.startswith(nt)]
            non_recursive = [p for p in prods if not p.startswith(nt)]

            if recursive:
                new_nt = nt + "'"
                new_grammar[nt] = [p + new_nt for p in non_recursive]
                new_grammar[new_nt] = [p + new_nt for p in recursive] + ['#']
            else:
                new_grammar[nt] = prods

        return new_grammar

    def display(self, new_grammar):
        print("\nGrammar after Left Recursion Removal:")
        for nt, prods in new_grammar.items():
            print(f"  {nt} -> {' | '.join(prods)}")


def main():
    lr = LeftRecursion()
    lr.read_input()
    new_grammar = lr.remove()
    lr.display(new_grammar)


if __name__ == '__main__':
    main()
