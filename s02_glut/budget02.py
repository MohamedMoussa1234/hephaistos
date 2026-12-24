# Budget-Rechner (Session 2): berechnet die Offsite-Kosten pro Team der erfundenen „Kaffeeklatsch GmbH“.
# total_costs() rechnet Kosten * Personen, total_costs_per_team() baut daraus den Ausgabesatz.
# Ausgabe z. B.: Team Blue hat 5 Personen im Team und Gesamtkosten von 299.80 gebucht: True

team = ("Blue", "Red")
persons = (5, 10)
cost = 59.96
booked = True


def total_costs(cost, person):
    return cost * person


def total_costs_per_team(team, person, cost, booked):
    return f"Team {team} hat {person} Personen im Team und Gesamtkosten von {total_costs(cost, person):.2f} gebucht: {booked}"


print(total_costs_per_team(team[0], persons[0], cost, booked))
print(total_costs_per_team(team[1], persons[1], cost, booked))
