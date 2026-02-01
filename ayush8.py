n = int(input())
arr = list(map(int, input().split()))
arr = [0 if x < 0 else x for x in arr]
print(*arr)
