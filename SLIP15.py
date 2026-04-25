#slip - 15
#Q.1
import matplotlib.pyplot as plt

games = ["Cricket", "Football", "Hockey", "Chess", "Tennis"]
students = [125, 59, 28, 19, 36]

plt.barh(games, students, color='blue')

plt.xlabel("Number of Students")
plt.ylabel("Games")
plt.title("Students Participation in Games")

plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3*np.pi, 3*np.pi, 100)
y = np.sin(x) + np.cos(x)

plt.plot(x, y, linestyle='-.')

plt.xlabel("x")
plt.ylabel("y")
plt.title("f(x) = sin(x) + cos(x)")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)

X, Y = np.meshgrid(x, y)
Z = X**4 - Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, color='black')

ax.set_title("Surface Plot of x^4 - y^2")

plt.show()

#Q.4

from sympy import Point, Line

P = Point(7, 3)
Q = Point(7, -5)
R = Point(7, 1)

# Check collinearity
print("Collinear:", Point.is_collinear(P, Q, R))

# Line PQ
line = Line(P, Q)

# Midpoint
mid = P.midpoint(Q)

print("Midpoint of PQ:", mid)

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

y = np.linspace(0, 30, 50)
x = (y**2) / 20

plt.plot(x, y)
plt.plot(x, -y)

plt.title("Parabola y^2 = 20x")
plt.xlabel("x")
plt.ylabel("y")

plt.grid()
plt.show()