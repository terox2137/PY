#slip - 14
#Q.1
import matplotlib.pyplot as plt

subjects = ["Mathematics", "English", "Biology", "Physics", "Chemistry"]
marks = [68, 45, 79, 56, 70]

plt.bar(subjects, marks, color='brown')

plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Marks Bar Graph")

plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0.1, 10, 100)  # log(0) undefined, so start from 0.1
y = np.log(x)

plt.plot(x, y, 'r--')

plt.xlabel("x")
plt.ylabel("y")
plt.title("y = log(x)")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-10, 10, 50)
y = np.linspace(-10, 10, 50)

X, Y = np.meshgrid(x, y)
Z = X**3 + Y**3

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, color='green')

ax.set_title("Surface Plot of x^3 + y^3")

plt.show()

#Q.4

from sympy import Point, Line

P = Point(7, 2)
Q = Point(1, 8)

# Distance
print("Distance:", P.distance(Q))

# Line
line = Line(P, Q)

# Slope
print("Slope:", line.slope)

# Equation
print("Equation:", line.equation())

#Q.5

from sympy import Point, Triangle

A = Point(2, 2)
B = Point(4, 2)
C = Point(3, 6)

triangle = Triangle(A, B, C)

# Centroid
print("Centroid:", triangle.centroid)

# Translation (x + 2)
A1 = A.translate(2, 0)
B1 = B.translate(2, 0)
C1 = C.translate(2, 0)

print("Translated Points:", A1, B1, C1)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(4, 16, 50)
y = np.sqrt(4*x)

plt.plot(x, y)
plt.plot(x, -y)

plt.title("Parabola y^2 = 4x")
plt.xlabel("x")
plt.ylabel("y")

plt.grid()
plt.show()