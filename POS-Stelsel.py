# Verkooppunt (POS) Stelsel

import os  # Word gebruik om die "maak skerm skoon" opdrag na die bedryfstelsel te stuur

# Hierdie lys stoor elke item. Elke item is self 'n lys met twee dele:
items = []

# POS-funksies: elke bewerking is in sy eie funksie


def clear_screen():
    # Maak die opdragprompt-venster skoon.
    # "cls" is die opdrag op Windows (CMD); "clear" word op ander stelsels gebruik.
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def show_menu():
    # Druk die keuses uit wat die gebruiker kan maak
    print("=============================")
    print("   VERKOOPPUNT (POS) STELSEL")
    print("=============================")
    print("  1  Voeg 'n item by")
    print("  2  Verwyder die laaste item")
    print("  3  Wys kwitansie en totaal")
    print("  4  Maak skerm skoon")
    print("  5  Stop")
    print("=============================")


def get_price(message):
    # Vra die gebruiker vir 'n prys en vra weer totdat 'n geldige getal ingetik word.
    # 'n Komma word na 'n punt verander, sodat "12,50" ook werk.
    # Dit keer dat die program afsluit as die gebruiker letters intik.
    while True:
        text = input(message).replace(",", ".")
        try:
            price = float(text)
            if price < 0:
                print("Die prys kan nie negatief wees nie. Probeer weer.")
            else:
                return price
        except ValueError:
            print("Dit is nie 'n geldige prys nie. Probeer weer.")


def add_item():
    # Vra vir die naam en prys van 'n item en stoor dit in die items-lys
    name = input("Voer die item se naam in: ").strip()
    if name == "":
        print("Die naam mag nie leeg wees nie.")
        return
    price = get_price("Voer die prys in (bv. 50.00): R")
    items.append([name, price])
    print(name + " is bygevoeg.")


def remove_last_item():
    # Verwyder die laaste item wat bygevoeg is, as daar wel items in die lys is
    if len(items) == 0:
        print("Daar is geen items om te verwyder nie.")
    else:
        removed = items.pop()
        print(removed[0] + " is verwyder.")


def calculate_total():
    # Tel al die pryse in die lys bymekaar en gee die groottotaal terug
    total = 0
    for item in items:
        total = total + item[1]
    return total


def show_receipt():
    # Wys elke gestoorde item met sy prys, 'n lyn, en dan die groottotaal
    if len(items) == 0:
        print("Daar is nog geen items nie.")
        return

    # Vind die langste naam sodat al die pryse netjies onder mekaar staan
    width = len("Totaal")
    for item in items:
        if len(item[0]) > width:
            width = len(item[0])

    print("")
    for item in items:
        print(item[0].ljust(width) + " R%.2f" % item[1])
    print("-" * (width + 10))
    print("Totaal".ljust(width) + " R%.2f" % calculate_total())


# Hoofprogram

# Sentinel-veranderlike: die lus hardloop solank dit True is.
# Wanneer die gebruiker kies om te stop, word dit False en die lus eindig.
running = True

show_menu()

# Die "for"-lus herhaal die kieslys tot 1000 keer.
for turn in range(1000):
    if not running:
        break

    choice = input("\nKies 'n opsie (1-5): ").strip()

    if choice == "1":
        add_item()
    elif choice == "2":
        remove_last_item()
    elif choice == "3":
        show_receipt()
    elif choice == "4":
        # Maak die skerm skoon en wys die kieslys weer
        clear_screen()
        show_menu()
    elif choice == "5":
        running = False
        print("Totsiens!")
    else:
        print("Ongeldige keuse. Kies asseblief 'n nommer van 1 tot 5.")