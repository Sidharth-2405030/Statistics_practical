x = []
y = []

num_var = int(input("How many variable do you want to enter: "))
for i in range(0, num_var):
    x_val = int(input("Enter x value: "))
    y_val = int(input("Enter y value: "))
    x.append(x_val)
    y.append(y_val)

val_find = int(input("For what value of x do you want to find y: "))
b = 0
for j in range (0, num_var):
    a = 1
    for k in range (0, num_var):
        if k!=j:
            a *= (val_find - x[k])/(x[j] - x[k])
    a = a * y[j]
    b += a

print(b)

