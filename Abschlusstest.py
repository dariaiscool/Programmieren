Name=input("Was ist dein Name?  ")
XP=input("Was ist dein XP?  ")
XP=float(XP)
if XP<0:
	print(f"Stopp! Dun willst mich doch nicht wahrhaftig veräppeln {Name} !? Gib eine Zahl über 0 ein! ")

elif XP>=0 and XP<=100:
	print(f"{Name}, du Bronze-Noob...")
	
elif XP>100 and XP<=200:
	print(f"{Name}, du bist ein Silber-Player!")
	
elif XP>200 and XP<=300:
	print(f"{Name}, du bist schon ein Gold-Profi, auf geht´s in die Mastermind-Liga!")
	
elif XP>300 and XP<=400:
	print(f"{Name}, du bist in der Mastermind-Liga!")
	
elif XP>400 and XP<=500:
	print(f"{Name}, jetzt bist du ein Diamanten-Gamer!")
	
elif XP>500 and XP<=1000:
	print(f"{Name}, schon ein Main-character!")
	
elif XP>1000:
	print(f"{Name}, jetzt bist du der Giga-Boss!")
