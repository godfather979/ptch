class SimpleAssembler:
    def __init__(self):
        self.lines = []
        self.symtab = {}
        self.start_addr = 0
        self.prog_name = ""
        self.prog_len = 0

    def read_input(self):
        n = int(input("Enter number of lines: "))
        print("Enter assembly lines:")
        for _ in range(n):
            self.lines.append(input().strip())

    def get_byte_size(self, operand):
        # C'ABC' -> 3 bytes, X'F1' -> 1 byte
        if operand.startswith("C'") and operand.endswith("'"):
            return len(operand[2:-1])
        elif operand.startswith("X'") and operand.endswith("'"):
            return len(operand[2:-1]) // 2
        return 1

    def pass1(self):
        locctr = 0

        for line in self.lines:
            parts = line.split()

            if len(parts) == 1 and parts[0] == "END":
                self.prog_len = locctr - self.start_addr
                break

            if len(parts) == 3 and parts[1] == "START":
                self.prog_name = parts[0]
                self.start_addr = int(parts[2], 16)
                locctr = self.start_addr
                continue

            label = "-"
            opcode = "-"
            operand = "-"

            if len(parts) == 3:
                label, opcode, operand = parts
            elif len(parts) == 2:
                opcode, operand = parts
            elif len(parts) == 1:
                opcode = parts[0]

            if label != "-":
                self.symtab[label] = format(locctr, "04X")

            if opcode == "WORD":
                locctr += 3
            elif opcode == "RESW":
                locctr += 3 * int(operand)
            elif opcode == "RESB":
                locctr += int(operand)
            elif opcode == "BYTE":
                locctr += self.get_byte_size(operand)
            elif opcode == "EQU":
                if operand.isdigit():
                    self.symtab[label] = format(int(operand), "04X")
            elif opcode not in ["START", "END"]:
                locctr += 3

        if self.prog_len == 0:
            self.prog_len = locctr - self.start_addr

    def display(self):
        print("\nSYMBOL TABLE")
        print("{:<15} {:<10}".format("Symbol", "Value"))
        print("-" * 25)
        for sym, val in self.symtab.items():
            print("{:<15} {:<10}".format(sym, val))

        print("\nH RECORD")
        print(f"H^{self.prog_name}^{format(self.start_addr, '06X')}^{format(self.prog_len, '06X')}")

        print("\nE RECORD")
        print(f"E^{format(self.start_addr, '06X')}")

def main():
    asm = SimpleAssembler()
    asm.read_input()
    asm.pass1()
    asm.display()

if __name__ == "__main__":
    main()