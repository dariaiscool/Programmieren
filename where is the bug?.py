stunden = input("Wie viele Stunden zockst du heute? ")
stunden=float(stunden)
if stunden >= 3:
    print("Zeit für eine kurze Pause!")
elif (stunden == 0):
	print("Wirst du heute noch zocken?!")
else:
    print("Läuft bei dir!")
