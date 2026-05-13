def precedence(op):
    if op in ['*', '/']:
        return 2
    if op in ['+', '-']:
        return 1
    return 0

def infix_to_postfix(expr):
    stack = []
    postfix = []

    for ch in expr:
        if ch.isalnum():
            postfix.append(ch)
        elif ch == '(':
            stack.append(ch)
        elif ch == ')':
            while stack and stack[-1] != '(':
                postfix.append(stack.pop())
            stack.pop()
        else:
            while stack and stack[-1] != '(' and precedence(stack[-1]) >= precedence(ch):
                postfix.append(stack.pop())
            stack.append(ch)

    while stack:
        postfix.append(stack.pop())

    return postfix

def generate_quad_triple(postfix):
    stack = []
    quad = []
    tri = []
    temp_no = 1

    for token in postfix:
        if token.isalnum():
            stack.append(token)
        else:
            b = stack.pop()
            a = stack.pop()
            t = f"t{temp_no}"
            temp_no += 1

            quad.append((token, a, b, t))
            tri.append((token, a, b))

            stack.append(t)

    return quad, tri

expr = input("Enter infix expression: ")

postfix = infix_to_postfix(expr)
print("\nPostfix:", " ".join(postfix))

quad, tri = generate_quad_triple(postfix)

print("\nQuadruples:")
print("Op\tArg1\tArg2\tResult")
for q in quad:
    print(q[0], "\t", q[1], "\t", q[2], "\t", q[3])

print("\nTriples:")
print("Index\tOp\tArg1\tArg2")
for i, t in enumerate(tri):
    print(i, "\t", t[0], "\t", t[1], "\t", t[2])