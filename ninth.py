def dec_to_bin(cislo):
    # funkce převede číslo na binární reprezentaci
    # číslo může být str i int
    # 7 -> "111"
    # 5 -> "101"

    cislo = int(cislo)

    if cislo == 0:
        return "0"

    vysledek = ""

    while cislo > 0:
        zbytek = cislo % 2
        vysledek = str(zbytek) + vysledek
        cislo = cislo // 2

    return vysledek


def test_bin_to_dec():
    assert dec_to_bin("0") == "0"
    assert dec_to_bin(1) == "1"
    assert dec_to_bin("100") == "1100100"
    assert dec_to_bin(101) == "1100101"
    assert dec_to_bin(127) == "1111111"
    assert dec_to_bin("128") == "10000000"


if __name__ == "__main__":
    test_bin_to_dec()
    print("Všechny testy prošly!")
    print(dec_to_bin(167))