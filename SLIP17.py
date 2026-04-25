#slip - 17
#Q.1
import matplotlib.pyplot as plt

subjects = ["Computer", "Mathematics", "Electronics", "Statistics", "English"]
marks = [60, 80, 65, 55, 70]

explode = [0.1, 0.1, 0.1, 0.1, 0.1]

plt.pie(marks, labels=subjects, explode=explode, autopct='%1.1f%%')

plt.title("Marks Distribution")
plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5*np.pi, 5*np.pi, 100)
y = np.sin(3*x + 1)

plt.plot(x, y, color='red', linestyle=':')

plt.xlabel("x")
plt.ylabel("y")
plt.title("f(x) = sin(3x + 1)")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-10, 20, 50)
y = np.linspace(-10, 20, 50)

X, Y = np.meshgrid(x, y)
Z = -(X**2 + Y**2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z)

ax.set_title("Surface Plot")

plt.show()

#Q.4

from sympy import symbols, Eq, solve

x, y = symbols('x y')

eq1 = Eq(x + y, 2)
eq2 = Eq(3*x + 2*y, 1)

solution = solve((eq1, eq2), (x, y))
print("Intersection:", solution)

# Slopes
m1 = -1
m2 = -3/2

print("Slope L1:", m1)
print("Slope L2:", m2)

#Q.5

from sympy import Point, RegularPolygon

center = Point(1, 2)
polygon = RegularPolygon(center, 1, 6)

print("Area:", polygon.area)
print("Perimeter:", polygon.perimeter)
print("Centroid:", polygon.centroid)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

r = 7
theta = np.linspace(0, 2*np.pi, 100)

x = r * np.cos(theta)
y = r * np.sin(theta)

plt.plot(x, y)

plt.title("Circle x^2 + y^2 = 49")
plt.gca().set_aspect('equal')

plt.grid()
plt.show()