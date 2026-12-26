


def teamcosts(personen, kosten):
    return personen * kosten

team_count = [4, 7, 2]              # = speichert die Liste unter dem Namen
allcosts = 0 
allteam = 0                       # Startwert, einmal vor der Schleife


for team in team_count:
    result = teamcosts(team, 1200)
    allcosts += result
    allteam += team
    print(f"Ein team mit {team} personen kostet {result} Euro")
print(f"Alle Teams zusammen sind {allteam} Personen und kosten insgesamt {allcosts}")


