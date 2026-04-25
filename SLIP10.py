#slip - 10
#Q.1
import matplotlib.pyplot as plt

years = ["2020", "2021", "2022", "2023", "2024"]
matches = [50, 40, 30, 67, 45]

plt.barh(years, matches, color='blue')

plt.xlabel("Number of Matches")
plt.ylabel("Year")
plt.title("Matches Played Per Year")

plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-10, 20, 100)
y = x**2 - 5

plt.plot(x, y, color='red', marker='>', linestyle='-')

plt.xlabel("x")
plt.ylabel("y")
plt.title("y = x^2 - 5")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(0, 2*np.pi, 50)
y = np.linspace(0, 2*np.pi, 50)

X, Y = np.meshgrid(x, y)
Z = np.cos(np.sqrt(np.abs(X**2 - Y**2)))

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_wireframe(X, Y, Z, color='green')

ax.set_title("Wireframe Plot")

plt.show()

#Q.4

from sympy import Point, RegularPolygon

center = Point(0, 0)
polygon = RegularPolygon(center, 5, 4)

print("Area:", polygon.area)
print("Perimeter:", polygon.perimeter)
print("Vertices:", polygon.vertices)
print("Angles:", polygon.angles)

#Q.5

from sympy import Point3D
import sympy as sp

A = Point3D(2, 0, 5)
B = Point3D(1, 5, 8)

theta = sp.pi

# Rotation about Y-axis: (x,z) → (−x, −z)
A1 = Point3D(-A.x, A.y, -A.z)
B1 = Point3D(-B.x, B.y, -B.z)

print("Rotated Points:", A1, B1)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

r = 12
theta = np.linspace(0, 2*np.pi, 100)

x = r * np.cos(theta)
y = r * np.sin(theta)

plt.plot(x, y)

plt.title("Circle x^2 + y^2 = 144")
plt.gca().set_aspect('equal')

plt.grid()
plt.show()