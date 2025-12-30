
def sort(lst):
    for i in range(len(lst)-1, 0, -1):
        for j in range(i):
            if lst[j]>lst[j+1]:
                temp = lst[j]
                lst[j]= lst[j+1]
                lst[j+1] = temp


list = [5,8,2,23,1,56,4,35]

sort(list)

print(list)