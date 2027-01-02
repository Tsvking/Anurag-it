players = (("Ava", 45), ("Liam", 78), ("Mia", 62))
highest_scorer = players[0]
for player in players:
    if player[1] > highest_scorer[1]:
        highest_scorer = player
print(highest_scorer[0], highest_scorer[1])
