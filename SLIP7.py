#slip - 7
#Q.1
import matplotlib.pyplot as plt

items = ["Food", "Education", "Rent", "Travelling", "Others"]
expenses = [20, 40, 30, 10, 15]

explode = [0.1, 0.1, 0.1, 0.1, 0.1]  # separate all slices

plt.pie(expenses, labels=items, explode=explode, autopct='%1.1f%%')

plt.title("Monthly Expenses Distribution")
plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = np.exp(x)

plt.plot(x, y, linestyle=':', color='blue')

plt.xlabel("x")
plt.ylabel("y")
plt.title("Graph of y = e^x")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-2*np.pi, 2*np.pi, 50)
y = np.linspace(-2*np.pi, 2*np.pi, 50)

X, Y = np.meshgrid(x, y)
Z = np.exp(X**2 + Y**2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, color='red')

ax.set_title("Surface Plot of e^(x^2 + y^2)")

plt.show()

#Q.4

from sympy import Point

P = Point(4, -5)
Q = Point(-7, 6)

# Reflection through y = -x → (x,y) -> (-y,-x)
P1 = Point(-P.y, -P.x)
Q1 = Point(-Q.y, -Q.x)

print("Reflected Points:", P1, Q1)

# Translation (x+2, y-3)
P2 = Point(P.x + 2, P.y - 3)
Q2 = Point(Q.x + 2, Q.y - 3)

print("Translated Points:", P2, Q2)

#Q.5

from sympy import Point, Polygon

A = Point(4,3)
B = Point(-4,3)
C = Point(-4,-3)
D = Point(4,-3)

poly = Polygon(A, B, C, D)

print("Area:", poly.area)
print("Perimeter:", poly.perimeter)
print("Centroid:", poly.centroid)
print("Angles:", poly.angles)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 40, 50)
y = np.sqrt(20*x)

plt.plot(x, y)
plt.plot(x, -y)

plt.title("Parabola y^2 = 20x")
plt.xlabel("x")
plt.ylabel("y")

plt.grid()
plt.show()