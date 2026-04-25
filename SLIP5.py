#slip - 5
#Q.1
import matplotlib.pyplot as plt

years = ["2016", "2017", "2018", "2019", "2020"]
sales = [45, 50, 60, 55, 70]

colors = ['red', 'blue', 'green', 'orange', 'purple']

plt.bar(years, sales, color=colors)

plt.xlabel("Year")
plt.ylabel("Sale of Newspaper")
plt.title("Newspaper Sales")

plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-20, 20, 100)
y = x**2 + 2*x + 5

plt.plot(x, y, 'r--')

plt.xlabel("x")
plt.ylabel("y")
plt.title("Graph of y = x^2 + 2x + 5")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-30, 30, 50)
y = np.linspace(-30, 30, 50)

X, Y = np.meshgrid(x, y)

Z = np.sqrt(np.abs(X**2 - Y**2))   # to avoid invalid values

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, color='brown')

ax.set_title("Surface Plot of sqrt(x^2 - y^2)")

plt.show()

#Q.4

from sympy import Point, Line

A = Point(2, -4)
B = Point(2, 8)

P = Point(5, 4)
Q = Point(-8, 3)

# Lines
line_AB = Line(A, B)
line_PQ = Line(P, Q)

# Intersection
intersection = line_AB.intersection(line_PQ)
print("Intersection:", intersection)

# Equations
print("Equation AB:", line_AB.equation())
print("Equation PQ:", line_PQ.equation())

# Distance from A to line PQ
distance = line_PQ.distance(A)
print("Distance:", distance)

#Q.5

from sympy import Point

O = Point(0, 0)
A = Point(7, -2)
B = Point(3, 6)

# Scaling (x*3, y*-7)
O1 = Point(O.x*3, O.y*(-7))
A1 = Point(A.x*3, A.y*(-7))
B1 = Point(B.x*3, B.y*(-7))

print("Scaled Points:", O1, A1, B1)

# Reflection through y = x (swap coordinates)
O2 = Point(O.y, O.x)
A2 = Point(A.y, A.x)
B2 = Point(B.y, B.x)

print("Reflected Points:", O2, A2, B2)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 30, 50)
y = np.sqrt(8*x)

plt.plot(x, y)
plt.plot(x, -y)

plt.title("Parabola y^2 = 8x")
plt.xlabel("x")
plt.ylabel("y")

plt.grid()
plt.show()