n = int(input())
arr = list(map(int, input().split()))
mx = arr[0]
for i in range(1, n):
    if arr[i] > mx:
        print(arr[i])
        break
    mx = max(mx, arr[i])
