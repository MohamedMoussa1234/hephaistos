

# Deine Aufgabe:

# Leg eine Liste teams mit drei Dictionaries an, jeweils mit name, persons und budget. 
    # Nimm Ops (4 Personen, 5000), Barista (7, 9000) und Marketing (2, 2000).
# Geh sie mit for durch und gib pro Team Name und Personenzahl aus.
# Übernimm teamcosts und prüf mit if, ob jedes Team in seinem eigenen Budget bleibt. Kosten pro Kopf bleiben 1200.

teams = [
    {"teamname": "Ops", "personen": 4, "budget": 5000},
    {"teamname": "Barista", "personen": 7, "budget": 9000},
    {"teamname": "Marketing", "personen": 2, "budget": 2000},
]

def teamcosts(personen, kosten):
    return personen * kosten


for team in teams:
    result = teamcosts(team['personen'], 1200)
    diff = team['budget'] - result
    if diff >= 0:
        print(f"Im Budget")
    else:
        print(f"Nicht im Budget")