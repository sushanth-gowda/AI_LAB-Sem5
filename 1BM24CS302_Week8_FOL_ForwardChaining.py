facts = [
    "American(Robert)",
    "Missile(T1)",
    "Owns(A,T1)",
    "Enemy(A,America)"
]

rules = [
    (["Missile(?x)"], "Weapon(?x)"),

    (["Missile(?x)", "Owns(A,?x)"],
     "Sells(Robert,?x,A)"),

    (["Enemy(?x,America)"], "Hostile(?x)"),

    (["American(?p)", "Weapon(?q)",
      "Sells(?p,?q,?r)", "Hostile(?r)"],
     "Criminal(?p)")
]


def parse(atom):
    name, args = atom.split("(")
    args = args[:-1].split(",")
    return name, args


def match(pattern, fact, sub=None):

    if sub is None:
        sub = {}

    p_name, p_args = parse(pattern)
    f_name, f_args = parse(fact)

    if p_name != f_name or len(p_args) != len(f_args):
        return None

    sub = sub.copy()

    for p, f in zip(p_args, f_args):

        if p.startswith("?"):

            if p in sub and sub[p] != f:
                return None

            sub[p] = f

        elif p != f:
            return None

    return sub


def substitute(atom, sub):

    name, args = parse(atom)

    new_args = [
        sub.get(arg, arg) for arg in args
    ]

    return name + "(" + ",".join(new_args) + ")"


def forward_chaining(facts, rules, goal):

    while True:

        new_facts = []

        for premises, conclusion in rules:

            substitutions = [{}]

            for premise in premises:

                next_substitutions = []

                for sub in substitutions:

                    for fact in facts:

                        result = match(premise, fact, sub)

                        if result is not None:
                            next_substitutions.append(result)

                substitutions = next_substitutions

            for sub in substitutions:

                new_fact = substitute(conclusion, sub)

                if new_fact not in facts and new_fact not in new_facts:

                    new_facts.append(new_fact)
                    print("Inferred:", new_fact)

                    if new_fact == goal:
                        return True

        if not new_facts:
            return goal in facts

        facts.extend(new_facts)


goal = "Criminal(Robert)"

print("Initial Facts:", facts)
print("\nForward Chaining Started...\n")

if forward_chaining(facts, rules, goal):
    print("\nGoal Proved:", goal)
else:
    print("\nGoal Not Proved")
