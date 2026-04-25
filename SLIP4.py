#slip - 4
#Q.1
import numpy as np
import matplotlib.pyplot as plt

# f(x) = x^3
x1 = np.linspace(-5, 5, 100)
y1 = x1**3

# g(x) = e^x
x2 = np.linspace(1, 10, 100)
y2 = np.exp(x2)

plt.figure()

# Subplot 1
plt.subplot(2,1,1)
plt.plot(x1, y1)
plt.title("f(x) = x^3")

# Subplot 2
plt.subplot(2,1,2)
plt.plot(x2, y2)
plt.title("g(x) = e^x")

plt.tight_layout()
plt.show()

#Q.2
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(1, 20, 100)
y = 2*x + 5

plt.plot(x, y, linestyle='--', color='skyblue')

plt.xlabel("x")
plt.ylabel("y")
plt.title("Graph of y = 2x + 5")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(0, 2*np.pi, 50)
y = np.linspace(0, 2*np.pi, 50)

X, Y = np.meshgrid(x, y)
Z = np.cos(X**2 + Y**2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_wireframe(X, Y, Z, color='brown')

ax.set_title("Wireframe Plot of cos(x^2 + y^2)")

plt.show()

#Q.4

from sympy import Point, Polygon

# Unit square
A = Point(0,0)
B = Point(1,0)
C = Point(1,1)
D = Point(0,1)

square = Polygon(A, B, C, D)

print("Area:", square.area)
print("Perimeter:", square.perimeter)
print("Centroid:", square.centroid)

#Q.5

from sympy import Point3D
import sympy as sp

P = Point3D(2, -1, 3)

# Rotation 90° about Z-axis → (x,y) -> (-y,x)
x_new = -P.y
y_new = P.x
z_new = P.z

Q = Point3D(x_new, y_new, z_new)

print("Rotated Point:", Q)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

r = 8
theta = np.linspace(0, 2*np.pi, 75)

x = r * np.cos(theta)
y = r * np.sin(theta)

plt.plot(x, y)

plt.title("Circle x^2 + y^2 = 64")
plt.gca().set_aspect('equal')

plt.grid()
plt.show()