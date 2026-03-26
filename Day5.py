```python
def maxmin(ar):
    b = 0
    c = ar[1]

    for i in ar:
        if i > b:
            b = i
        if i < c:
            c = i

    print("largest ", b)
    print("smallest ", c)

n = int(input("Enter range: "))
ar = []

for i in range(0, n):
    b = int(input("Enter digit: "))
    ar.append(b)

maxmin(ar)
```

---

## Types of Taking Input

```python
1. n = int(input(""))
2. a = int(input(""))
   b = int(input(""))
3. a, b = map(int(input("").split())
4. ls = list(map(int(input("").split()))
5. arr = eval(input())
```

---

## Remove Duplicate

```python
def remove(ar):
    ls = []
    for i in ar:
        if i not in ls:
            ls.append(i)
    return(ls)

n = int(input("Enter range: "))
ar = []

for i in range(0, n):
    b = int(input("Enter digit: "))
    ar.append(b)

print(remove(ar))
```

---

## Pattern

```python
i = 1
j = 10

while i < j:
    if i == 3 and j == 8:
        i = i + 1
        j = j - 1
        continue

    print(i, "\t", j)
    i = i + 1
    j = j - 1
```

**Output**

```
1     10
2     9
4     7
5     6
```

---

## Alternating Positive and Negative Numbers in an Array

```python
arr = [1, -2, 3, -4, -1, 4]

pos = []
neg = []

# separate positive and negative numbers
for i in arr:
    if i >= 0:
        pos.append(i)
    else:
        neg.append(i)

result = []
i = j = 0

# arrange alternately
while i < len(pos) and j < len(neg):
    result.append(pos[i])
    result.append(neg[j])
    i += 1
    j += 1

# # add remaining elements
# result.extend(pos[i:])
# result.extend(neg[j:])

# print(result)
```
