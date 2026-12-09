def zamiana_na_onp(wyr):
    waga = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}
    stos = []
    output = []
    for i in wyr.replace("(", " ( ").replace(")", " ) ").split():
        if i in waga:
            while stos and stos [-1] != "(" and (waga[stos[-1]] > waga[i] or (waga[stos[-1]] == waga[i] and i != "^")):
                output.append(stos.pop())
            stos.append(i)
        elif i == "(":
            stos.append(i)
        elif i == ")":
            while stos[-1] != "(":
                output.append(stos.pop())
            stos.pop()
        else:
            output.append(i)
    while stos:
        output.append(stos.pop())
    return " ".join(output)

def oblicz(wyr):
    stos = []
    operacje = {"+": lambda a, b: a + b,
        "-": lambda a, b: b - a,
        "*": lambda a, b: a * b,
        "/": lambda a, b: b / a,
        "^": lambda a, b: b ** a}

    for i in wyr.split():
        if i in operacje:
            x = stos.pop()
            y = stos.pop()
            stos.append(operacje[i](x, y))
        else:
            stos.append(float(i))
    return stos[0]

wyr = str(input("Wpisz wyrazenie: "))
print(oblicz(zamiana_na_onp(wyr)))
print(zamiana_na_onp(wyr))