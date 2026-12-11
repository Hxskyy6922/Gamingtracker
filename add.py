def addgames(game):
    name = input("Name: ").strip()
    while name == "":
        name = input("Name darf nicht lehr sein: ").strip()

    while True:
        try:
            hours = float(input("Stunden gespielt: "))
            if hours >= 0:
                break

        except ValueError:
            pass
        print("Bitte einfügen sie ein Zahl, 0 oder höher")

    game.append({"Name": name, "Stunden": hours})
    print(name, "hinzugefügt")


game = []
addgames(game)

print("\nDeine Spiele:")
for g in game:
    print(g["Name"], "-", g["Stunden"], "Stunden")