benutzer = {}  # hier werden Benutzername und Passwort gespeichert


def registrieren():
    name = input("Benutzername: ")
    if name in benutzer:
        print("Der Name ist schon vergeben.")
        return
    passwort = input("Passwort: ")
    benutzer[name] = passwort
    print("Konto erstellt!")


def einloggen():
    name = input("Benutzername: ")
    passwort = input("Passwort: ")
    if name in benutzer and benutzer[name] == passwort:
        print(f"Willkommen, {name}!")
    else:
        print("Benutzername oder Passwort falsch.")


while True:
    print("\n1) Einloggen")
    print("2) Registrieren")
    print("0) Beenden")
    wahl = input("Deine Wahl: ")

    if wahl == "1":
        einloggen()
    elif wahl == "2":
        registrieren()
    elif wahl == "0":
        break
    else:
        print("Ungültige Eingabe.")

