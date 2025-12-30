
pos = -1

def search(list,n):
    l = 0
    u = len(list) - 1

    while l <= u:
        mid = ( l + u)//2
        if list[mid] == n:
            globals() ['pos'] = mid
            return True
        else:
            if list[mid] < n:
                l = mid + 1
            else:
                u = mid - 1
    return False

lst = sorted([12,34,23,13,53,31,65,45,76,57])

print(lst)

n =53

if search(lst,n):
    print("found at ", pos +1)