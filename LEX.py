class LexicalAnalyser:
    def __init__(self):
        self.code = []
        self.keywords = {'int', 'float', 'char', 'if', 'else', 'while', 'for', 'return', 'switch', 'case'}
        self.operators = {'+', '-', '*', '/', '=', '<', '>', '<=', '>=', '==', '!='}
        self.delimiters = {';', ',', '(', ')', '{', '}'}

    def read_input(self):
        n = int(input("Enter number of lines: "))
        for i in range(n):
            self.code.append(input(f"Line {i+1}: "))

    def tokenize(self, line):
        tokens = []
        i = 0
        line = line.strip()
        while i < len(line):
            if line[i].isspace():
                i += 1

            elif line[i].isalpha() or line[i] == '_':
                tok = ''
                while i < len(line) and (line[i].isalnum() or line[i] == '_'):
                    tok += line[i]; i += 1
                if tok in self.keywords:
                    tokens.append((tok, 'KEYWORD'))
                else:
                    tokens.append((tok, 'IDENTIFIER'))

            elif line[i].isdigit():
                tok = ''
                while i < len(line) and (line[i].isdigit() or line[i] == '.'):
                    tok += line[i]; i += 1
                tokens.append((tok, 'NUMBER'))

            elif line[i:i+2] in self.operators:
                tokens.append((line[i:i+2], 'OPERATOR'))
                i += 2

            elif line[i] in self.operators:
                tokens.append((line[i], 'OPERATOR'))
                i += 1

            elif line[i] in self.delimiters:
                tokens.append((line[i], 'DELIMITER'))
                i += 1

            else:
                i += 1

        return tokens

    def analyse(self):
        print(f"\n{'Token':<20} {'Type'}")
        print('-' * 35)
        for line in self.code:
            for tok, typ in self.tokenize(line):
                print(f"{tok:<20} {typ}")


def main():
    la = LexicalAnalyser()
    la.read_input()
    la.analyse()


if __name__ == '__main__':
    main()