# 1) Frequency in list (without dictionary)

arr = list(map(int, input().split()))

for i in range(len(arr)):
    count = 0
    already = False

    for j in range(i):
        if arr[i] == arr[j]:
            already = True
            break

    if already:
        continue

    for j in range(len(arr)):
        if arr[i] == arr[j]:
            count += 1

    print(arr[i], count)


# 2) Value which has prime frequency

arr = list(map(int, input().split()))

def prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


for i in range(len(arr)):
    count = 0
    already = False

    for j in range(i):
        if arr[i] == arr[j]:
            already = True
            break

    if already:
        continue

    for j in range(len(arr)):
        if arr[i] == arr[j]:
            count += 1

    if prime(count):
        print(arr[i])