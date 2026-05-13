class FirstFollow:
    def __init__(self):
        self.grammar = {}
        self.terminals = set()
        self.non_terminals = set()
        self.start = ''
        self.first = {}
        self.follow = {}

    def read_input(self):
        n = int(input("Enter number of productions: "))
        for i in range(n):
            prod = input(f"Production {i+1} (e.g. E->E+T|T): ").strip()
            lhs, rhs = prod.split('->')
            lhs = lhs.strip()
            if i == 0:
                self.start = lhs
            self.grammar[lhs] = [r.strip() for r in rhs.split('|')]
            self.non_terminals.add(lhs)

        for lhs, prods in self.grammar.items():
            for prod in prods:
                for ch in prod:
                    if ch not in self.non_terminals and ch != '#':
                        self.terminals.add(ch)

    def compute_first(self, symbol, visited=None):
        if visited is None:
            visited = set()
        if symbol in self.first:
            return self.first[symbol]
        if symbol in self.terminals or symbol == '#':
            return {symbol}
        if symbol in visited:
            return set()
        visited.add(symbol)

        result = set()
        for prod in self.grammar.get(symbol, []):
            if prod == '#':
                result.add('#')
            else:
                for ch in prod:
                    ch_first = self.compute_first(ch, visited)
                    result |= (ch_first - {'#'})
                    if '#' not in ch_first:
                        break
                else:
                    result.add('#')
        self.first[symbol] = result
        return result

    def compute_follow(self):
        for nt in self.non_terminals:
            self.follow[nt] = set()
        self.follow[self.start].add('$')

        changed = True
        while changed:
            changed = False
            for lhs, prods in self.grammar.items():
                for prod in prods:
                    for i, ch in enumerate(prod):
                        if ch in self.non_terminals:
                            before = len(self.follow[ch])
                            rest = prod[i+1:]
                            if rest:
                                first_rest = set()
                                all_nullable = True
                                for r in rest:
                                    f = self.compute_first(r)
                                    first_rest |= (f - {'#'})
                                    if '#' not in f:
                                        all_nullable = False
                                        break
                                self.follow[ch] |= first_rest
                                if all_nullable:
                                    self.follow[ch] |= self.follow[lhs]
                            else:
                                self.follow[ch] |= self.follow[lhs]
                            if len(self.follow[ch]) > before:
                                changed = True

    def display(self):
        print("\nFIRST sets:")
        for nt in self.non_terminals:
            print(f"  FIRST({nt}) = {{ {', '.join(sorted(self.first[nt]))} }}")

        print("\nFOLLOW sets:")
        for nt in self.non_terminals:
            print(f"  FOLLOW({nt}) = {{ {', '.join(sorted(self.follow[nt]))} }}")


def main():
    ff = FirstFollow()
    ff.read_input()
    for nt in ff.non_terminals:
        ff.compute_first(nt)
    ff.compute_follow()
    ff.display()


if __name__ == '__main__':
    main()
