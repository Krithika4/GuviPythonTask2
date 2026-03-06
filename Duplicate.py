#Duplicate

list1 = [2,3,4,5]
list2 = [2,3,6,7,5]
list3 = [3,2,8,9]

for i in list1:
    if i in list2 and i in list3:
        print("Duplicates",i)