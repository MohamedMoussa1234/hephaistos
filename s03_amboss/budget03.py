def teamcosts(personen, kosten):
    return personen * kosten

team_count = [4, 7, 2]
budget = 5000        # Grenze pro Team
allcosts = 0         # Startwerte für die laufenden Summen
allteam = 0

for team in team_count:
    result = teamcosts(team, 1200)
    allcosts += result
    allteam += team

    if result > budget:
        diff = result - budget
        print(f"Team mit {team} Personen: {result} €, {diff} € über dem Budget von {budget} €")
    else:
        print(f"Team mit {team} Personen: {result} €, im Budget von {budget} €")

print(f"Alle Teams zusammen: {allteam} Personen, {allcosts} €")