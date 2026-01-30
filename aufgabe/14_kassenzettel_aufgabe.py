# Gegeben ist eine Liste mit Dictionary von Produkten die gekauft werden sollen.
# Schreibe das Programm zur ausgabe des Kassenzettels
produkte = [
    {'id': 40158, 'name': 'Laptop', 'preis': 100.0, 'anzahl': 4, 'mwst': 19},
    {'id': 49032, 'name': 'Tablet', 'preis': 12.5, 'anzahl': 2, 'mwst': 19},
    {'id': 96590, 'name': 'Smartphone', 'preis': 15.0, 'anzahl': 4, 'mwst': 7},
    {'id': 18036, 'name': 'Kaffeemaschine', 'preis': 17.5, 'anzahl': 6, 'mwst': 19},
    {'id': 73245, 'name': 'Kühlschrank', 'preis': 20.0, 'anzahl': 8, 'mwst': 19},
    {'id': 51449, 'name': 'Waschmaschine', 'preis': 22.5, 'anzahl': 10, 'mwst': 7}
]

kunde_gibt = {"500": 2, '200': 0, "100": 1, '50': 0, '20': 0, '10': 0, '5': 0, '2': 0, '1': 0, '0,50': 0, '0,20': 0,
              '0,10': 0, '0,05': 0, '0,02': 0, '0,01': 0}


#                  Kaufland
#              Berlinerstr. 120
#                Berlin 10000
#              Tel: 030/123456
#                                Preis Euro
# Laptop
#    4 * 100.00                     400.00
# Tablet
#    2 * 12.50                       25.00
# Smartphone
#    4 * 15.00                       60.00
# Kaffeemaschine
#    6 * 17.50                      105.00
# Kühlschrank
#    8 * 20.00                      160.00
# Waschmaschine
#   10 * 22.50                      225.00
# Summe                             975.00
# Euro                    €        1100.00
# Rückgeld                          125.00
# Steuer %   Brutto   Netto         Steuer
# A 19,00%   690.00 579.83          110.17
# B 07,00%   285.00 266.36           18.64
#
#   Datum: 31.10.24	 Zeit:  10:59:15

# ALLE floats auf 2 stellen runden
def produkt_kaufpreis(prod_dic: dict) -> float:
    # TODO: Berechne den Kaufpreis als (Anzahl x Preis) und gib ihn zurück. Zeile 22 400.00
    g = round(prod_dic["preis"] * prod_dic["anzahl"])
    return g

def summe_kaufpreis(prod_list: list) -> float:
    # TODO: Berechne den Kaufpreis aller Produkte in der Liste mit hilfe der produkt_kaufpreis func Zeile 33 975.00
    g = 0
    for elem in produkte:
        g += produkt_kaufpreis(elem)
    return g

def brutto_mwst_19(prod_list: list) -> float:
    # TODO: Berechne den Bruttopreis aller Produkte mit 19% Zeile 37: 690.00
    b = 0
    for elem in produkte:
        if elem["mwst"] == 19:
            b += round(elem["preis"] * elem["anzahl"], 2)
    return b

def brutto_mwst_7(prod_list: list) -> float:
    # TODO: Berechne den Bruttopreis aller Produkte mit 7% Zeile 38: 285.00
    b = 0
    for elem in produkte:
        if elem["mwst"] == 7:
            b += round(elem["preis"] * elem["anzahl"], 2)
    return b

def netto_mwst_19(prod_list: list) -> float:
    # TODO: Berechne den Nettopreis aller Produkte mit 19% Zeile 37: 579.83
    n = 0
    for elem in produkte:
        if elem["mwst"] == 19:
            n += round((elem["preis"] * elem["anzahl"] / 119 * 100), 2)
    return n

def netto_mwst_7(prod_list: list) -> float:
    # TODO: Berechne den Nettopreis aller Produkte mit 7% Zeile 38: 266.36
    n = 0
    for elem in produkte:
        if elem["mwst"] == 7:
            n += (elem["preis"] * elem["anzahl"] / 107 * 100)
    n = round(n, 2)
    return n

def mwst_betrag_19(prod_list: list) -> float:
    # TODO: Berechne die Mwst_betrag aller Produkte mit 19% Zeile: 37 110.17
    m = brutto_mwst_19(produkte) - (brutto_mwst_19(produkte) / 119 * 100)
    m = round(m, 2)
    return(m)

def mwst_betrag_7(prod_list: list) -> float:
    # TODO: Berechne die Mwst_betrag aller Produkte mit 7% Zeile 38: 18.64
    m = brutto_mwst_7(produkte) - (brutto_mwst_7(produkte) / 107 * 100)
    m = round(m, 2)
    return (m)

def kunde_zahlt(geld_dic: dict) -> float:
    # TODO: Berechne die vom Kunden erhaltene Geldsumme Zeile:34 1100.00
    s = 0
    for key, value in geld_dic.items():
        if "," in key:
            rw = float("0." + key[2:])
            s += rw * value
        else:
            s += float(key) * value
    return(s)

def kunde_rueckgeld(kaufpreis: float, bezahlt: float) -> float:
    # TODO: Berechne das Rückgeld Zeile:35 125.00
    r = bezahlt - kaufpreis
    return(r)

def print_kassenzettel(prod_liste: list, geld_dic: dict) -> str:
    # TODO: Erstelle einen string siehe oben
    print("""                  Kaufland
              Berlinerstr. 120
                Berlin 10000
              Tel: 030/123456
                                Preis Euro""")

    pass


def wechsel_geld(rueckgeld: float) -> dict:
    # Liste der verfügbaren Scheine und Münzen (von groß zu klein)
    geld = {"500": 0, '200': 0, "100": 0, '50': 0, '20': 0, '10': 0, '5': 0, '2': 0, '1': 0, '0,50': 0, '0,20': 0,
            '0,10': 0, '0,05': 0, '0,02': 0, '0,01': 0}
    # TODO:  Definiere eine Funktion, die berechnet, wie viele Scheine und Münzen ein Kassierer zurückgeben muss.
    pass

#####################################################
# main

print("\n01 - Berechne den Kaufpreis als (Anzahl x Preis) und gib ihn zurück.")
for teil_dic in produkte:
    g = produkt_kaufpreis(teil_dic)
    print(f"{teil_dic["name"]}\n\t{g:.2f}")

print("\n02 - Berechne den Kaufpreis aller Produkte in der Liste mit hilfe der produkt_kaufpreis func")
g = summe_kaufpreis(produkte)
print(f"Gesamtpreis\n\t{g:.2f}")

print("\n03 - Berechne den Bruttopreis aller Produkte mit 19%")
b = brutto_mwst_19(produkte)
print(f"Gesamt-Brutto-Preis aller Produkte mit 19%:\n\t{b:.2f}")

print("\n04 - Berechne den Bruttopreis aller Produkte mit 7%")
b = brutto_mwst_7(produkte)
print(f"Gesamt-Brutto-Preis aller Produkte mit  7%:\n\t{b:.2f}")

print("\n05 - Berechne den Nettopreis aller Produkte mit 19%")
n = netto_mwst_19(produkte)
print(f"Gesamt-Netto-Preis aller Produkte mit 19%:\n\t{n:.2f}")

print("\n06 - Berechne den Nettopreis aller Produkte mit 7%")
n = netto_mwst_7(produkte)
print(f"Gesamt-Netto-Preis aller Produkte mit 7%:\n\t{n:.2f}")

print("\n07 - Berechne die Mwst_Betrag aller Produkte mit 19%")
m = mwst_betrag_19(produkte)
print(f"Mwst-Betrag aller Produkte mit 19%:\n\t{m:.2f}")

print("\n08 - Berechne die Mwst_Betrag aller Produkte mit 7%")
m = mwst_betrag_7(produkte)
print(f"Mwst-Betrag aller Produkte mit 7%:\n\t{m:.2f}")

print("\n09 - Berechne die vom Kunden erhaltene Geldsumme")
s = kunde_zahlt(kunde_gibt)
print(f"Gezahlt:\n\t {s:.2f}")

print("\n10 - Berechne das Rückgeld")
r = kunde_rueckgeld(g, s)
print(f"Rückgeld:\n\t {r:.2f}")

print("\n11 - Erstelle einen string siehe oben")
print_kassenzettel(produkte, s)