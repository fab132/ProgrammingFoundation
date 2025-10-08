#lifePoint_PKM1 = 160
#lifePoint_PKM2 = 70

#attackPoints_PKM1 = 60
#attackPoints_PMK2 = 20


lifePoint_PKM1 = int(input("Enter life points for Pokemon 1: "))
lifePoint_PKM2 = int(input("Enter life points for Pokemon 2: "))

attackPoints_PKM1 = int(input("Enter attack points for Pokemon 1: "))
attackPoints_PKM2 = int(input("Enter attack points for Pokemon 2: "))

result_of_battle = lifePoint_PKM2 - attackPoints_PKM1

if result_of_battle < 0:
    print("Pokemon is dead")
else:
    print("The Pokemon has reminding lifepoints", result_of_battle)