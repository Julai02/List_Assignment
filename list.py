#creting empty list and appenfind elements
my_list =[]

my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# insert new element
my_list.insert(1,15)

#add many elements
my_list.extend([50,60,70])

#del the last element
my_list.pop()
#sort list
my_list.sort()
#find the index of 30
index_of_30=my_list.index(30)
print("The index of 30 is:",index_of_30)