def read_program():
    n = int(input("Enter number of lines: "))
    prog = []
    for _ in range(n):
        prog.append(input().strip())
    return prog

def macro_processor(prog):
    mnt = []     # [macro_name, start_index, end_index]
    mdt = []     # [index, line]
    interm = []
    final = []

    i = 0
    mdt_index = 1

    while i < len(prog):
        line = prog[i]
        parts = line.split()

        if len(parts) >= 2 and parts[1] == "MACRO":
            macro_name = parts[0]
            params = parts[2].split(",") if len(parts) > 2 else []
            start = mdt_index

            mdt.append([mdt_index, line])
            mdt_index += 1
            i += 1

            while i < len(prog) and prog[i] != "MEND":
                body_line = prog[i]

                for pno, param in enumerate(params, start=1):
                    body_line = body_line.replace(param, f"?{pno}")

                mdt.append([mdt_index, body_line])
                mdt_index += 1
                i += 1

            mdt.append([mdt_index, "MEND"])
            end = mdt_index
            mdt_index += 1

            mnt.append([macro_name, start, end])

        else:
            interm.append(line)

        i += 1

    print("\nMNT:")
    for row in mnt:
        print(row)

    print("\nMDT:")
    for row in mdt:
        print(row)

    print("\nINTERMEDIATE FILE:")
    for line in interm:
        print(line)

    call_no = 0
    for line in interm:
        parts = line.split()
        done = False

        for macro_name, start, end in mnt:
            if parts[0] == macro_name:
                done = True
                call_no += 1
                args = parts[1].split(",") if len(parts) > 1 else []

                print(f"\nALA for call {call_no}:")
                for idx, arg in enumerate(args, start=1):
                    print(idx, arg)

                for idx in range(start + 1, end):
                    stmt = mdt[idx - 1][1]

                    for pno, arg in enumerate(args, start=1):
                        stmt = stmt.replace(f"?{pno}", arg)

                    final.append(stmt)
                break

        if not done:
            final.append(line)

    print("\nEXPANDED CODE:")
    for line in final:
        print(line)

prog = read_program()
macro_processor(prog)