# Generic table-driven predictive parser

def to_prod(x):
    if x == "ε":
        return ["ε"]
    if isinstance(x, str):
        return x.split()
    return x

def parse_input(parsing_table, start_symbol, non_terminals, input_string):
    stack = ["$", start_symbol]
    tokens = input_string.split() + ["$"]
    i = 0

    while len(stack) > 0:
        top = stack.pop()
        current = tokens[i]

        # match terminal
        if top == current:
            i += 1

        # non-terminal: use parsing table
        elif top in non_terminals:
            key = (top, current)
            if key not in parsing_table:
                print("REJECTED")
                return

            production = parsing_table[key]
            production = to_prod(production)

            if production != ["ε"]:
                for sym in reversed(production):
                    stack.append(sym)

        else:
            print("REJECTED")
            return

    if i == len(tokens):
        print("ACCEPTED")
    else:
        print("REJECTED")


# -------------------------
# CHANGE ONLY THIS PART
# -------------------------
non_terminals = {"S", "A", "B", "E", "E'", "T", "T'", "F"}

parsing_table = {
    # Example grammar:
    # S -> a S b | ε

    ("S", "a"): "a S b",
    ("S", "$"): "ε",
}

start_symbol = "S"

inp = input("Enter input string with spaces between tokens: ")
parse_input(parsing_table, start_symbol, non_terminals, inp)