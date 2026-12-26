


def teamcosts(personen, kosten):
    return personen * kosten

team_count = [4, 7, 2]              # = speichert die Liste unter dem Namen
allcosts = 0 
allteam = 0                       # Startwert, einmal vor der Schleife
budget = 5000


for team in team_count:
    result = teamcosts(team, 1200)
    allcosts += result
    allteam += team
    if result > budget:
        print(f"Ein Team mit {team} Personen ist über dem Budget von 5000€ und kostet {result} Euro")
    else:
        print(f"Ein Team mit {team} Personen ist nicht über dem Budget von 5000€ und kostet {result} Euro")



### Trenner ### 

# Weiter mit if: Dein Code trifft jetzt Entscheidungen. Bisher macht die Schleife mit jedem Team dasselbe.
# Mit if reagiert sie je nach Wert unterschiedlich, wie WENN in Excel.

