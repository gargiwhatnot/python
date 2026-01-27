friends = ["DEEP", "GIGI", "AVINASH"] #array
len(friends)
print(len(friends))
for friend in friends: #string
    print(friend)

for index in range (10):
    print(index)

for index in range (3, 10):
    print(index)

for index in range(5):
    if index == 0:
        print("FIRST")
    else:
        print("no interation")
        #what is this doing?
        #it is print FIRST only in index[0]
        #in index[1,2,3,4] it is printing no interation