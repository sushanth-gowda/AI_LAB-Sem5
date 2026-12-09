from itertools import count

def variable(x):
    return x.startswith("?")

def standardize(clause):
    suffix = next(counter)
    mapping = {}

    result = []

    for neg, pred, args in clause:
        new_args = []

        for arg in args:
            if variable(arg):
                if arg not in mapping:
                    mapping[arg] = arg + str(suffix)
                new_args.append(mapping[arg])
            else:
                new_args.append(arg)

        result.append((neg, pred, tuple(new_args)))

    return result

def walk(x, sub):
    while variable(x) and x in sub:
        x = sub[x]
    return x

def unify(a, b, sub):
    a = walk(a, sub)
    b = walk(b, sub)

    if a == b:
        return True

    if variable(a):
        sub[a] = b
        return True

    if variable(b):
        sub[b] = a
        return True

    return False

def apply(literal, sub):
    neg, pred, args = literal
    return (neg, pred, tuple(walk(x, sub) for x in args))

def canonical(clause):
    mapping = {}
    result = []

    for neg, pred, args in clause:
        new_args = []

        for arg in args:
            if variable(arg):
                if arg not in mapping:
                    mapping[arg] = "?v" + str(len(mapping))
                new_args.append(mapping[arg])
            else:
                new_args.append(arg)

        result.append((neg, pred, tuple(new_args)))

    return tuple(sorted(result))

def resolve(c1, c2):
    c1 = standardize(c1)
    c2 = standardize(c2)

    results = []

    for i, l1 in enumerate(c1):
        for j, l2 in enumerate(c2):

            if l1[0] == l2[0] or l1[1] != l2[1]:
                continue

            if len(l1[2]) != len(l2[2]):
                continue

            sub = {}
            valid = True

            for a, b in zip(l1[2], l2[2]):
                if not unify(a, b, sub):
                    valid = False
                    break

            if valid:
                new_clause = [
                    apply(l, sub)
                    for k, l in enumerate(c1) if k != i
                ]

                new_clause += [
                    apply(l, sub)
                    for k, l in enumerate(c2) if k != j
                ]

                new_clause = list(dict.fromkeys(new_clause))

                if any(
                    (not neg, pred, args) in new_clause
                    for neg, pred, args in new_clause
                ):
                    continue

                results.append(new_clause)

    return results

counter = count()

KB = [
    [(True, "food", ("?x",)),
     (False, "likes", ("John", "?x"))],

    [(False, "food", ("Apple",))],

    [(False, "food", ("vegetables",))],

    [(True, "eats", ("?y", "?z")),
     (False, "killed", ("?y",)),
     (False, "food", ("?z",))],

    [(False, "eats", ("Anil", "Peanuts"))],

    [(False, "alive", ("Anil",))],

    [(True, "eats", ("Anil", "?w")),
     (False, "eats", ("Harry", "?w"))],

    [(False, "killed", ("?x",)),
     (False, "alive", ("?x",))],

    [(True, "alive", ("?x",)),
     (True, "killed", ("?x",))]
]

KB.append([
    (True, "likes", ("John", "Peanuts"))
])

seen = {canonical(c) for c in KB}

print("Starting Resolution...")

proved = False

while True:
    new_clauses = []

    for i in range(len(KB)):
        for j in range(i + 1, len(KB)):

            resolvents = resolve(KB[i], KB[j])

            for clause in resolvents:

                if len(clause) == 0:
                    print("\nEmpty clause obtained: {}")
                    print("Goal Proved!")
                    proved = True
                    break

                key = canonical(clause)

                if key not in seen:
                    seen.add(key)
                    new_clauses.append(clause)
                    print("New resolvent:", clause)

            if proved:
                break

        if proved:
            break

    if proved:
        break

    if not new_clauses:
        break

    KB.extend(new_clauses)

if not proved:
    print("\nGoal Not Proved")
