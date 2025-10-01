print("Je bent in een doolhof beland en je moet richting kiezen: links/rechts/rechtdoor")
keuze1 = input("welke richting ga je op:\n")
if keuze1 == "links":
    print("je bent doodgelopen")
elif keuze1 == "rechtdoor":
    print("je hebt een goede keuze gemaakt, kies nu rechtdoor of rechts")
    keuze2 = input("rechtdoor of rechts:\n")
    if keuze2 == "rechtdoor":
        print("je hebt gewonnen")
    elif keuze2 == "rechts":
        print("helaas je bent doodgelopen")
    else:
        print("foute invoer")
elif keuze1 == "rechts":
    print("helaas je bent doodgelopen")