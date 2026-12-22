
# Was wir bauen: einen kleinen Budget-Rechner. Die erfundene Firma „Kaffeeklatsch GmbH“ plant ein Team-Offsite, und dein Programm rechnet aus, was es kostet.
# Was rein kommt: Teamname, Anzahl Personen, Kosten pro Person und ob schon gebucht ist.
# Was am Ende rauskommt, zum Beispiel:
# Team Ops: 12 Personen, 540.0 € gesamt, gebucht: False

team_name = "Ops"
team_count = 8
costs = 149.90
booked = False

total = team_count * costs
print(f" Team {team_name}: {team_count}, {total:.2f}€ gesamt, gebucht {booked}")