i = [1, 2, 3, 4, 5]
o = [2, 3, 4, 5, 5]

w = 0.0
b = 0.0

lr = 0.01
epochs = 10000

for epoch in range(epochs):
    twg = 0
    tbg = 0

    for x, a in zip(i, o):
        prediction = x * w + b
        error = a - w

        twg += x * error
        tbg += error

        wg = twg / len(i)
        bg = tbg / len(o)
        