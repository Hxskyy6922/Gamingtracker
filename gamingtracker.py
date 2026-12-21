

# Alle Definitionen hier!!!!!!!
#Speicher System
import json

file_name = "system.txt"

def save_value():
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(benutzer, f, indent=4, ensure_ascii=False)
    print("Daten gespeichert!")


def load_value():
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


benutzer = load_value()

# Registrieren
def registrieren():
    name = input("Benutzername: ").strip()
    if name == "":
        print("Der Benutzername darf nicht leer sein.")
        return
    if name in benutzer:
        print("Der Name ist schon vergeben.")
        return

    passwort = input("Passwort: ")
    if passwort == "":
        print("Das Passwort darf nicht leer sein.")
        return
    benutzer[name] = {"Passwort": passwort, "Spiele": []}
    save_value()

    print("Konto erstellt!")
    if name in benutzer and benutzer[name]["Passwort"] == passwort:
           print(f"Willkommen, {name}!")
           spielmenu(name)
# Einloggen
def einloggen():
    name = input("Benutzername: ")
    if name == "":
        print("Der Benutzername darf nicht leer sein.")
        return
    passwort = input("Passwort: ")
    if name in benutzer and benutzer[name]["Passwort"] == passwort:
        print(f"Willkommen, {name}!")
        spielmenu(name)
    if passwort == "":
        print("Der Passwort darf nicht leer sein.")
        return
    else:
        print("Benutzername oder Passwort falsch.")


# Spiele hinzufügen
def addgames(name):
    spielname = input("Name des Spiels: ").strip()
    if spielname == "":
        print("Der Name darf nicht leer sein.")
        return

    for spiel in benutzer[name]["Spiele"]:
        if spiel["Name"].lower() == spielname.lower():
            print("Dieses Spiel existiert bereits!")
            return
    while True:
        try:
            hours = float(input("Stunden gespielt: "))

            if hours >= 0:
                break

            print("Stunden dürfen nicht negativ sein.")

        except ValueError:
            print("Bitte eine gültige Zahl eingeben.")

    benutzer[name]["Spiele"].append(
        {"Name": spielname, "Stunden": hours, "Kills": 0, "Deaths": 0}
    )
    save_value()

    print(spielname, "hinzugefügt!")

# Spiele löschen
def delete_game(name):
    spiele = benutzer[name]["Spiele"]

    if len(spiele) == 0:
        print("Du hast noch keine Spiele hinzugefügt.")
        return

    print("\n--- SPIEL LÖSCHEN ---")

    for i, spiel in enumerate(spiele):
        print(f"{i + 1}) {spiel['Name']}")

    try:
        wahl = int(input("Welches Spiel möchtest du löschen? ")) - 1

        if wahl < 0 or wahl >= len(spiele):
            print("Ungültige Auswahl.")
            return

    except ValueError:
        print("Bitte eine Zahl eingeben.")
        return

    bestaetigung = input(
        f"Möchtest du {spiele[wahl]['Name']} wirklich löschen? (ja/nein): "
    ).lower()

    if bestaetigung == "ja":
        geloescht = spiele.pop(wahl)
        print(geloescht["Name"], "wurde gelöscht!")
    else:
        print("Löschen abgebrochen.")


# KD rechner
def kd_rechner(name):
    spiele = benutzer[name]["Spiele"]

    if len(spiele) == 0:
        print("Du hast noch keine Spiele hinzugefügt.")
        return

    print("\n--- KD RECHNER ---")

    for i, spiel in enumerate(spiele):
        print(f"{i + 1}) {spiel['Name']}")

    try:
        wahl = int(input("Wähle ein Spiel: ")) - 1

        if wahl < 0 or wahl > len(spiele):
            print("Ungültige Auswahl.")
            return

    except ValueError:
        print("Bitte eine Zahl eingeben.")
        return

    spiel = spiele[wahl]

    kills = int(input("Kills: "))
    deaths = int(input("Deaths: "))

    spiel["Kills"] += kills
    spiel["Deaths"] += deaths

    if spiel["Deaths"] == 0:
        kd = "Unendlich" if spiel["Kills"] > 0 else "Nicht defeniert"
    else:
        kd = round(spiel["Kills"] / spiel["Deaths"], 2)

    print(f"\n--- {spiel['Name']} ---")
    print(f"Gesamtkills: {spiel['Kills']}")
    print(f"Gesamttode: {spiel['Deaths']}")
    print(f"Deine KD: {kd}")


# Spiele anzeigen
def zeigespiele(name):
    spiele = benutzer[name]["Spiele"]

    if len(spiele) == 0:
        print("Du hast noch keine Spiele hinzugefügt.")
        return

    print("\nDeine Spiele:")

    for spiel in spiele:
        print(
            spiel["Name"],
            "-",
            spiel["Stunden"],
            "Stunden",
            "-",
            "Kills :",
            spiel["Kills"],
            "-",
            "Tode :",
            spiel["Deaths"],
        )


# Hauptmenu
def spielmenu(name):
    while True:
        print("\n--- GAME MENU ---")
        print("1) Spiel hinzufügen")
        print("2) Spiele anzeigen")
        print("3) KD Rechner")
        print("4) Spiel löschen")
        print("0) Ausloggen")

        wahl = input("Deine Wahl: ")

        if wahl == "1":
            addgames(name)

        elif wahl == "2":
            zeigespiele(name)

        elif wahl == "3":
            kd_rechner(name)

        elif wahl == "4":
            delete_game(name)

        elif wahl == "0":
            print("Du wurdest ausgeloggt.")
            break

        else:
            print("Ungültige Eingabe.")


while True:
    print("\n--- HAUPTMENÜ ---")
    print("1) Einloggen")
    print("2) Registrieren")
    print("0) Beenden")

    wahl = input("Deine Wahl: ")

    if wahl == "1":
        einloggen()

    elif wahl == "2":
        registrieren()

    elif wahl == "0":
        print("Programm beendet.")
        break

    else:
        print("Ungültige Eingabe.")




   