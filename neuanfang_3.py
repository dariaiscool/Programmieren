Name=input("Wie heißt du?  ")
Lieblingszahl=input("Was ist deineLieblingszahl?  ")
Lieblingszahl=float(Lieblingszahl)
Mediennutzung=input("Wie lange zockst du oder hörst du Musik unter der Woche? Gib eines von beiden in Stunden an.  ")
Mediennutzung=float(Mediennutzung)
ERGEBNIS=Mediennutzung*Lieblingszahl
print(f"{Name}, dein Ergebnis lautet {ERGEBNIS}")
