# 1-mashq
n = int(input())
print(bin(n)[2:])
# 2-mashq
n = int(input())
s = str(n)
power = len(s)

total = sum(int(i)**power for i in s)
print(total == n)
# 3-mashq
import math
a, b = map(int, input().split())
print(math.gcd(a, b))
# 4-mashq
import math
a, b = map(int, input().split())
print(a*b // math.gcd(a,b))
# 5-mashq
nums = list(map(int, input().split()))

res = []
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        res.append((nums[i], nums[j]))

print(res)
