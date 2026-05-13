def find_leaders(code):

    leaders=set()

    leaders.add(0)

    for i,line in enumerate(code):

        if "goto" in line:

            target=int(line.split()[-1])-1

            leaders.add(target)

            if i+1 < len(code):
                leaders.add(i+1)

    return sorted(leaders)


def form_blocks(code,leaders):

    blocks=[]

    for i in range(len(leaders)):

        start=leaders[i]

        if i+1 < len(leaders):
            end=leaders[i+1]
        else:
            end=len(code)

        blocks.append(code[start:end])

    return blocks


n=int(input("Enter number of statements: "))

code=[]

print("Enter TAC:")

for _ in range(n):
    code.append(input())

leaders=find_leaders(code)

print("\nLeaders:")

for l in leaders:
    print(l+1)

blocks=form_blocks(code,leaders)

print("\nBasic Blocks:")

for i,block in enumerate(blocks):

    print(f"\nBlock {i+1}")

    for stmt in block:
        print(stmt)

print("\nNumber of Blocks:",len(blocks))