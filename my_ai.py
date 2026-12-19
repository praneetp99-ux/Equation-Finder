i = [1, 2, 3, 4, 5, 6, 7]
o = [1, 4, 9, 16, 25, 36, 49]

w = 0.0
b = 0.0

epochs = 10000
lr = 0.001

for epoch in range(epochs):
    twg = 0.0
    tbg = 0.0

    for x, a in zip(i, o):
        p = w * x**2 + b
        e = a - p

        twg += x**2 * e
        tbg += e

    w += lr * twg / len(i)
    b += lr * tbg / len(o)

l = float(input("What's x? "))
print("Answer, ", w * l**2 + b)