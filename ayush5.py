n = int(input())
arr = list(map(int, input().split()))
print(sum(arr[i] for i in range(0, n, 2)))
