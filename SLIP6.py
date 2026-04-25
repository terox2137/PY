#slip - 6
#Q.1
import numpy as np
import matplotlib.pyplot as plt

# f(x) = x^2
x1 = np.linspace(-10, 10, 100)
y1 = x1**2

# g(x) = e^(2x+4)
x2 = np.linspace(1, 20, 100)
y2 = np.exp(2*x2 + 4)

plt.figure()

# Subplot 1
plt.subplot(1,2,1)
plt.plot(x1, y1)
plt.title("f(x) = x^2")

# Subplot 2
plt.subplot(1,2,2)
plt.plot(x2, y2)
plt.title("g(x) = e^(2x+4)")

plt.tight_layout()
plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-10, 10, 50)
y = x**2 + 5

plt.plot(x, y, color='red', marker='>', linestyle='-')

plt.xlabel("x")
plt.ylabel("y")
plt.title("Graph of y = x^2 + 5")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(0, 2*np.pi, 50)
y = np.linspace(0, 2*np.pi, 50)

X, Y = np.meshgrid(x, y)
Z = np.sin(X**2 + Y**2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_wireframe(X, Y, Z, color='brown')

ax.set_title("Wireframe Plot of sin(x^2 + y^2)")

plt.show()

#Q.4

from sympy import Point, RegularPolygon

center = Point(0, 0)
polygon = RegularPolygon(center, 4, 5)

# Area
print("Area:", polygon.area)

# Scaling (x*3, y*2)
scaled_vertices = [Point(p.x*3, p.y*2) for p in polygon.vertices]

print("Scaled Vertices:")
for v in scaled_vertices:
    print(v)

#Q.5

from sympy import Point, Polygon

A = Point(2,2)
B = Point(6,2)
C = Point(6,6)
D = Point(2,6)

poly = Polygon(A, B, C, D)

print("Area:", poly.area)
print("Perimeter:", poly.perimeter)
print("Angles:", poly.angles)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

r = 6
theta = np.linspace(0, 2*np.pi, 75)

x = r * np.cos(theta)
y = r * np.sin(theta)

plt.plot(x, y)

plt.title("Circle x^2 + y^2 = 36")
plt.gca().set_aspect('equal')

plt.grid()
plt.show()