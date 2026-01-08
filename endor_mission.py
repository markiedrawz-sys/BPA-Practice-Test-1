# Whitacre, Marquise


rebel_squads= input("Enter number of Rebel squads ")
reb1 = input("Enter your squad 1:")
print(f" squad {reb1}")


target1 = input("Enter targets hit in Sector 1 (0-100):  ")
target2 = input("Enter targets hit in Sector 2 (0-100):  ")
target3 = input("Enter targets hit in Sector 3 (0-100):  ")
target4 = input("Enter targets hit in Sector 4 (0-100):  ")
target5 = input("Enter targets hit in Sector 5 (0-100):  ")


reb2 = input("Enter your squad:")
print(f" squad {reb2}")

target12 = input("Enter targets hit in Sector 1 (0-100):  ")
target22 = input("Enter targets hit in Sector 2 (0-100):  ")
target32 = input("Enter targets hit in Sector 3 (0-100):  ")
target42 = input("Enter targets hit in Sector 4 (0-100):  ")
target52 = input("Enter targets hit in Sector 5 (0-100):  ")

total1 = int(target1) + int(target2) + int(target3) + int(target4) + int(target5)
print(f" Total targets hit by the squad {reb1} {total1}")
total2 = int(target12) + int(target22) + int(target32) + int(target42) + int(target52)
print(f" Total targets hit by the squad {reb2} {total2}")

average1 = sum([int(target1), int(target2), int(target3), int(target4), int(target5)]) / 5
print(f" average targets that are hit by the squad {reb1} {average1}")

average2 = sum([int(target12), int(target22), int(target32), int(target42), int(target52)]) / 5
print(f" average targets that are hit by the squad {reb2} {average2}")

date = input("Enter the mission date (MM/DD/YYYY): ")
print(f" Mission Date: {date} ")
print(" End of Mission Report ") 