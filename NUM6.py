def dodavach(dodatok):
    def add(x):
        return x + dodatok
    return add
dodaj_5 = dodavach(5)
print(dodaj_5(10))

dodaj_10 = dodavach(10)
print(dodaj_10(7))
