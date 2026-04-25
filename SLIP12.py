#slip - 12
#Q.1
import matplotlib.pyplot as plt

subjects = ["Mathematics", "English", "Biology", "Physics", "Chemistry"]
marks = [84, 48, 60, 35, 72]

plt.pie(marks, labels=subjects, autopct='%1.1f%%')

plt.title("Marks Distribution")
plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-np.pi, np.pi, 100)
y = np.cos(2*x)

plt.plot(x, y, 'r--')

plt.xlabel("x")
plt.ylabel("y")
plt.title("y = cos(2x)")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-10, 10, 50)
y = np.linspace(-10, 10, 50)

X, Y = np.meshgrid(x, y)
Z = np.sin(X**2 + Y**2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_wireframe(X, Y, Z, color='brown')

ax.set_title("Wireframe Plot")

plt.show()

#Q.4

from sympy import Point

P = Point(0, 0)
Q = Point(1, 1)
R = Point(-7, 5)

# Distances from P
print("Distance PQ:", P.distance(Q))
print("Distance PR:", P.distance(R))

# Midpoint of QR
mid = Q.midpoint(R)
print("Midpoint of QR:", mid)

#Q.5

from sympy import Point, Polygon
import sympy as sp

A = Point(1,1)
B = Point(-1,1)
C = Point(-1,-1)
D = Point(1,-1)

poly = Polygon(A, B, C, D)

# Angles
print("Angles:", poly.angles)

# Rotation by π/3
theta = sp.pi/3
rotated = [Point(
    p.x*sp.cos(theta) - p.y*sp.sin(theta),
    p.x*sp.sin(theta) + p.y*sp.cos(theta)
) for p in poly.vertices]

print("Rotated Points:")
for p in rotated:
    print(p)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

r = 4
theta = np.linspace(0, 2*np.pi, 50)

x = r * np.cos(theta)
y = r * np.sin(theta)

plt.plot(x, y)

plt.title("Circle x^2 + y^2 = 16")
plt.gca().set_aspect('equal')

plt.grid()
plt.show()