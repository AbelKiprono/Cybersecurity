import numpy as np
import matplotlib.pyplot as plt

#Objective function: simple convex quadratic

def objective(x):
    return x[0] ** 2

#1. Define renge
r_min, r_max = -5.0, 5.0

#generate X values
inputs = np.arange(r_min, r_max, 0.1000)
# Compute corresponding y = f(x)

results = [objective([x] )for x in inputs]


#4. Plot function
plt.plot(inputs, results, label='f(x) = x^2')
plt.axvline(x=0.0, linestyle='--', color='red', label='Optimum at x=0')
plt.title('Objective function')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()