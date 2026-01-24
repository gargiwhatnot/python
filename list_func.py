lucky_numbers = [4, 8, 15, 16, 23, 24]
friends = ["Deep", "Avinash", "Gargi", "Gargi","Bhumika", "Anushka"]

friends.extend(lucky_numbers)
friends.append("GiGi")
friends.insert(1, "GIGI")
friends.remove("GIGI")
friends.pop()

friends.reverse()

print(friends.index("Gargi"))
print(friends.count("Gargi"))

print(friends)
friends2=friends.copy()
print(friends2)


