
import numpy as np
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 5, 4, 5]

n = len(x)

b = (n*sum(i*j for i,j in zip(x,y)) - sum(x)*sum(y)) / (n*sum(i*i for i in x) - sum(x)**2)

a = (sum(y) - b*sum(x)) / n

print("a =", a)
print("b =", b)
print("Regression Equation: y =", a, "+", b, "x")

y_pred = [a + b*i for i in x]

plt.scatter(x, y, label="Data Points")
plt.plot(x, y_pred, color="red", label="Regression Line")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Linear Regression")
plt.legend()
plt.show()
