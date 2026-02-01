n = int(input())
arr = list(map(int, input().split()))
avg = (sum(arr) - max(arr) - min(arr)) // (n - 2)
print(avg)
