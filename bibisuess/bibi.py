dinge = ["Ball", "Mo", "Schildkröte"]
lieblingsding = "Mo"

def ist_bibi_gluecklich(gegenstand):
    return gegenstand == lieblingsding   # ergibt True oder False

for ding in dinge:
    if ist_bibi_gluecklich(ding):
        print(f"Bibi bekommt {ding} und ist glücklich")
    else:
        print(f"Bibi bekommt {ding} und ist nicht glücklich")