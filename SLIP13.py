#slip - 13
#Q.1
import matplotlib.pyplot as plt

subjects = ["Mathematics", "English", "Biology", "Physics", "Chemistry"]
marks = [85, 15, 50, 67, 77]

plt.pie(marks, labels=subjects, autopct='%1.1f%%')

plt.title("Marks Distribution (Percentage)")
plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-np.pi, np.pi, 100)
y = np.cos(x**2)

plt.plot(x, y, 'r--')

plt.xlabel("x")
plt.ylabel("y")
plt.title("y = cos(x^2)")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-10, 10, 50)
y = np.linspace(-10, 10, 50)

X, Y = np.meshgrid(x, y)
Z = X**2 - Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_wireframe(X, Y, Z, color='brown')

ax.set_title("Wireframe Plot")

plt.show()

#Q.4

from sympy import Point, Polygon
import sympy as sp

P = Point(0,0)
Q = Point(1,1)
R = Point(-1,1)
S = Point(-1,-1)
T = Point(1,-1)

poly = Polygon(P, Q, R, S, T)

# Centroid
print("Centroid:", poly.centroid)

# Rotation π radians
theta = sp.pi

rotated = [Point(
    p.x*sp.cos(theta) - p.y*sp.sin(theta),
    p.x*sp.sin(theta) + p.y*sp.cos(theta)
) for p in poly.vertices]

print("Rotated Points:")
for p in rotated:
    print(p)

#Q.5

from sympy import Point, Triangle

A = Point(1,3)
B = Point(3,3)
C = Point(4,5)

triangle = Triangle(A, B, C)

print("Area:", triangle.area)
print("Perimeter:", triangle.perimeter)
print("Angles:", triangle.angles)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

r = 5
theta = np.linspace(0, 2*np.pi, 50)

x = r * np.cos(theta)
y = r * np.sin(theta)

plt.plot(x, y)

plt.title("Circle x^2 + y^2 = 25")
plt.gca().set_aspect('equal')

plt.grid()
plt.show()