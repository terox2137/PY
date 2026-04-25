#slip - 18
#Q.1
import matplotlib.pyplot as plt

ages = [21,29,35,21,41,36,32,24,43,27,38,34,31,22,39,26,34,26,44,37,37,31,30,22,39]

bins = [20,25,30,35,40,45]

plt.hist(ages, bins=bins, color='maroon', edgecolor='black')

plt.xlabel("Age Groups")
plt.ylabel("Number of Donors")
plt.title("Blood Donor Age Distribution")

plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-7, 10, 100)
y = 2*x**2 + 6*x + 10

plt.plot(x, y)

plt.xlabel("x")
plt.ylabel("y")
plt.title("y = 2x^2 + 6x + 10")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-15, 10, 50)
y = np.linspace(-15, 10, 50)

X, Y = np.meshgrid(x, y)
Z = -(X**2 + Y**2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, color='green')

ax.set_title("Surface Plot")

plt.show()

#Q.4

from sympy import symbols, Eq, solve
import sympy as sp

x, y = symbols('x y')

eq1 = Eq(x + y, 2)
eq2 = Eq(3*x + 2*y, 1)

# Intersection
solution = solve((eq1, eq2), (x, y))
print("Intersection:", solution)

# Slopes
m1 = -1
m2 = -3/2

# Angle
angle = sp.atan((m2 - m1)/(1 + m1*m2))
print("Angle:", angle)

#Q.5

from sympy import Point, Polygon
import sympy as sp

A = Point(1,3)
B = Point(3,5)
C = Point(5,4)
D = Point(4,2)

poly = Polygon(A,B,C,D)

# Convex check
print("Is Convex:", poly.is_convex())

# Rotation about point (2,3)
theta = sp.pi/3
center = Point(2,3)

rotated = [Point(
    (p.x-center.x)*sp.cos(theta) - (p.y-center.y)*sp.sin(theta) + center.x,
    (p.x-center.x)*sp.sin(theta) + (p.y-center.y)*sp.cos(theta) + center.y
) for p in poly.vertices]

print("Rotated Points:")
for p in rotated:
    print(p)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

r = 10
theta = np.linspace(0, 2*np.pi, 60)

x = r * np.cos(theta)
y = r * np.sin(theta)

plt.plot(x, y)

plt.title("Circle x^2 + y^2 = 100")
plt.gca().set_aspect('equal')

plt.grid()
plt.show()