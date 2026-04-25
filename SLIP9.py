#slip - 9
#Q.1
import numpy as np
import matplotlib.pyplot as plt

# f(x) = sin(x^2)
x1 = np.linspace(-10, 10, 100)
y1 = np.sin(x1**2)

# g(x) = cos(x^2)
x2 = np.linspace(0, np.pi, 100)
y2 = np.cos(x2**2)

plt.figure()

# subplot 1
plt.subplot(2,1,1)
plt.plot(x1, y1)
plt.title("f(x) = sin(x^2)")

# subplot 2
plt.subplot(2,1,2)
plt.plot(x2, y2)
plt.title("g(x) = cos(x^2)")

plt.tight_layout()
plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-10, 10, 100)
y = x**2 + np.exp(2*x + 5)

plt.plot(x, y, color='red', linestyle='-.')

plt.xlabel("x")
plt.ylabel("y")
plt.title("y = x^2 + e^(2x+5)")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-20, 20, 50)
y = np.linspace(-20, 20, 50)

X, Y = np.meshgrid(x, y)
Z = X**3 + Y**3

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, color='pink')

ax.set_title("Surface Plot of x^3 + y^3")

plt.show()

#Q.4

from sympy import Point, Polygon

A = Point(0,0)
B = Point(1,0)
C = Point(1,1)
D = Point(0,1)

square = Polygon(A,B,C,D)

print("Area:", square.area)
print("Perimeter:", square.perimeter)
print("Centroid:", square.centroid)
print("Angles:", square.angles)

#Q.5

from sympy import Point3D

A = Point3D(2, 3, 5)
B = Point3D(-4, 7, 9)

# Reflection through XZ-plane (y -> -y)
A1 = Point3D(A.x, -A.y, A.z)
B1 = Point3D(B.x, -B.y, B.z)

print("Reflected Points:", A1, B1)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 30, 75)
y = np.sqrt(36*x)

plt.plot(x, y)
plt.plot(x, -y)

plt.title("Parabola y^2 = 36x")
plt.xlabel("x")
plt.ylabel("y")

plt.grid()
plt.show()