#slip - 11
#Q.1
import matplotlib.pyplot as plt

marks = [71,29,35,21,66,32,24,27,38,44,51,42,49,86,94,46,57,47,41,50,46]

bins = [20,40,60,80,100]

plt.hist(marks, bins=bins, color='brown', edgecolor='black')

plt.xlabel("Marks Range")
plt.ylabel("Number of Students")
plt.title("Histogram of Marks")

plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, np.pi/2, 100)
y = x**2 + np.cos(2*x + 5)

plt.plot(x, y, color='red', marker='>', linestyle='-')

plt.xlabel("x")
plt.ylabel("y")
plt.title("y = x^2 + cos(2x + 5)")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(0, 2*np.pi, 50)
y = np.linspace(0, 2*np.pi, 50)

X, Y = np.meshgrid(x, y)
Z = np.sin(np.sqrt(X**2 + Y**2))

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, color='brown')

ax.set_title("Surface Plot")

plt.show()

#Q.4

from sympy import symbols, Eq, solve

x, y = symbols('x y')

# Equations
eq1 = Eq(3*x + 5*y, 4)
eq2 = Eq(x - 5*y, 8)

# Intersection
solution = solve((eq1, eq2), (x, y))
print("Intersection:", solution)

# Slopes
m1 = -3/5
m2 = 1/5

# Angle formula
import sympy as sp
angle = sp.atan((m2 - m1)/(1 + m1*m2))
print("Angle:", angle)

#Q.5

from sympy import Point, Polygon

O = Point(0,0)
A = Point(5,0)
C = Point(5,2)
D = Point(0,2)

poly = Polygon(O, A, C, D)

# Check point inside
P = Point(5,1)
print("Inside:", poly.encloses_point(P))

# Translation (x+3, y+3)
translated = poly.translate(3,3)
print("Translated Polygon:", translated)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 50, 50)
y = np.sqrt(40*x)

plt.plot(x, y)
plt.plot(x, -y)

plt.title("Parabola y^2 = 40x")
plt.xlabel("x")
plt.ylabel("y")

plt.grid()
plt.show()