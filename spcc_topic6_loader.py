progaddr = int("4000", 16)

prog1 = [
    "H^PROG1^000000^00107A",
    "D^ALPHA^000030",
    "T^000000^1E^141033281030301015",
    "M^000007^05^+PROG2",
    "E^000000"
]

prog2 = [
    "H^PROG2^000000^00003A",
    "D^BETA^000015",
    "T^000000^1E^141033281030301015",
    "E^000000"
]

programs = [prog1, prog2]

# ---------------- PASS 1 ----------------

estab = {}

csaddr = progaddr

for prog in programs:

    header = prog[0].split("^")

    csect = header[1]

    length = int(header[3], 16)

    estab[csect] = csaddr

    for rec in prog:

        if rec.startswith("D"):

            parts = rec.split("^")

            symbol = parts[1]

            rel = int(parts[2], 16)

            estab[symbol] = csaddr + rel

    csaddr += length


print("\nESTAB")

for k,v in estab.items():

    print(k, format(v,'04X'))


# ---------------- PASS 2 ----------------

memory = {}

mod_records = []

csaddr = progaddr

for prog in programs:

    header = prog[0].split("^")

    length = int(header[3],16)

    for rec in prog:

        if rec.startswith("T"):

            parts = rec.split("^")

            start = int(parts[1],16)

            code = parts[3]

            addr = csaddr + start

            for i in range(0,len(code),6):

                obj = code[i:i+6]

                memory[addr] = obj

                addr += 3

        elif rec.startswith("M"):

            mod_records.append((csaddr,rec))

    csaddr += length


# ---------- APPLY MODIFICATION ----------

for base,rec in mod_records:

    parts = rec.split("^")

    symbol = parts[3][1:]

    target = base + 9

    if target in memory:

        old = memory[target]

        opcode = old[:2]

        old_addr = int(old[2:],16)

        new_addr = old_addr + estab[symbol]

        memory[target] = opcode + format(new_addr,'04X')[-4:]


# ---------- FINAL MEMORY MAP ----------

print("\nFINAL MEMORY MAP")

for addr in sorted(memory.keys()):

    print(format(addr,'04X'),":",memory[addr])