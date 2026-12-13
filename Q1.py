def f(x):
    return -x * x + 4 * x

x = float(input("Enter starting value: "))
step = 0.1

while True:
    if f(x + step) > f(x):
        x = x + step
    elif f(x - step) > f(x):
        x = x - step
    else:
        break

print("Maximum value of x:", round(x, 2))
print("Maximum value of function:", round(f(x), 2))
