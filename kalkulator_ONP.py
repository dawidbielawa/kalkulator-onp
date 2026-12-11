def zamiana_na_onp(wyr):
    waga = {"+": 1, "-": 1, "*": 2, "/": 2}
    stos = []
    output = []
    potrzebna_liczba = True
    if not wyr == "stop":
        for i in wyr.replace("(", " ( ").replace(")", " ) ").split():
            if i in waga:
                if potrzebna_liczba:
                    print("Brak liczby przed operatorem.")
                    return None
                while stos and stos[-1] != "(" and (waga[stos[-1]] > waga[i]):
                    output.append(stos.pop())
                stos.append(i)
                potrzebna_liczba = True
            elif i == "(":
                if not potrzebna_liczba:
                    print("Brak operatora przed nawiasem.")
                    return None
                stos.append(i)
            elif i == ")":
                if potrzebna_liczba:
                    print("Pusty nawias.")
                    return None
                while stos and stos[-1] != "(":
                    output.append(stos.pop())
                if not stos:
                    print("Zbędny nawias zamykający.")
                    return None
                else:
                    stos.pop()
            else:
                try:
                    float(i)
                except ValueError:
                    print("Niedozwolony znak: ", i)
                    return None
                if not potrzebna_liczba:
                    print("Brak operatora przed liczbą.")
                    return None
                output.append(i)
                potrzebna_liczba = False

        if potrzebna_liczba:
            print("Wyrażenie jest puste lub kończy się oporatorem / otwarciem nawiasu.")
            return None
        
        while stos:
            if stos[-1] == "(":
                print("Niezamkniętny nawias.")
                return None
            else:
                output.append(stos.pop())

        return " ".join(output)

def oblicz(wyr):
    stos = []
    operacje = {"+": lambda a, b: a + b,
        "-": lambda a, b: b - a,
        "*": lambda a, b: a * b,
        "/": lambda a, b: b / a}
    for i in wyr.split():
        if i in operacje:
            try:
                a = stos.pop()
                b = stos.pop()
                stos.append(operacje[i](a, b))
            except ZeroDivisionError:
                return "Nie możesz dzielić przez 0"
                break
        else:
            stos.append(float(i))
    return stos[0]

while True:
    wyr = str(input("Wpisz wyrazenie: "))
    if zamiana_na_onp(wyr) is not None:
        print(zamiana_na_onp(wyr))
        print(oblicz(zamiana_na_onp(wyr)))
    if wyr == "stop":
        break