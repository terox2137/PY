#slip - 19
#Q.1
import matplotlib.pyplot as plt

animals = ["Wild Animals", "Grazing Animals", "Birds", "Water Animals", "Reptiles"]
numbers = [150, 400, 225, 175, 50]

explode = [0.1, 0.1, 0.1, 0.1, 0.1]

plt.pie(numbers, labels=animals, explode=explode, autopct='%1.1f%%')

plt.title("Animal Distribution")
plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, np.pi/2 - 0.1, 50)  # avoid infinity
y = np.tan(x)

plt.plot(x, y, color='green')

plt.xlabel("x")
plt.ylabel("y")
plt.title("y = tan(x)")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(1, 10, 50)
y = np.linspace(1, 10, 50)

X, Y = np.meshgrid(x, y)
Z = -(X**3 + Y**3)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z)

ax.set_title("Surface Plot")

plt.show()

#Q.4

from sympy import Point, Line
import sympy as sp

A = Point(7, 2)
B = Point(3, -4)

# Line AB
line1 = Line(A, B)

# Line 2: 2x - y = 1 → slope = 2
m1 = line1.slope
m2 = 2

# Angle
angle = sp.atan((m2 - m1)/(1 + m1*m2))
print("Angle:", angle)

#Q.5

from sympy import Point, Polygon

A = Point(3,3)
B = Point(3,6)
C = Point(8,6)
D = Point(7,2)

poly = Polygon(A,B,C,D)

P = Point(4,4)

# Check inside
print("Inside:", poly.encloses_point(P))

# Scaling (x*4, y*3)
scaled = [Point(p.x*4, p.y*3) for p in poly.vertices]

print("Scaled Points:")
for p in scaled:
    print(p)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 100, 50)
y = np.sqrt(28*x)

plt.plot(x, y)
plt.plot(x, -y)

plt.title("Parabola y^2 = 28x")
plt.xlabel("x")
plt.ylabel("y")

plt.grid()
plt.show()