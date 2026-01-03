n = 0
s = 0

x = int(input("Enter number: "))

if x == -1:
    m = -1
    a = -1
    print(n, s, m, a)
else:
    m = x
    while x != -1:
        n = n + 1
        s = s + x
        if x < m:
            m = x
        x = int(input("Enter number: "))
    a = s / n
    print(n, s, m, a)

# it looks like I learned how to use git today