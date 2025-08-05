signups = [
    ("Liam", "Science"),
    ("Emma", "Art"),
    ("Olivia", "Science"),
    ("Liam", "Art"), 
    ("Noah", "Art"),
    ("Emma", "Science") 
]
science_club=set()
art_club=set()
already_signed_up=set()
for name,club in signups:
    if name in already_signed_up:
        continue
    already_signed_up.add(name)

    if club=="Science":
        science_club.add(name)
    elif club=="Art":
        art_club.add(name)

print("club lists:")
print("science club:",science_club)
print("art club:",art_club)           