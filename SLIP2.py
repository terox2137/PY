#slip - 2
#Q.1
import matplotlib.pyplot as plt

sports = ["Cricket", "Football", "Badminton", "Hockey", "Other"]
students = [34, 50, 24, 10, 82]

plt.pie(students, labels=sports, autopct='%1.1f%%')

plt.title("Sports Distribution (in Percentage)")
plt.show()

#Q.2
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 100)
y = x**2 + 5

plt.plot(x, y, 'g--')   # green dashed

plt.xlabel("x")
plt.ylabel("y")
plt.title("Graph of y = x^2 + 5")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-20, 20, 50)
y = np.linspace(-20, 20, 50)

X, Y = np.meshgrid(x, y)
Z = X**2 - Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_wireframe(X, Y, Z, color='brown')

ax.set_title("Wireframe Plot of f(x,y) = x^2 - y^2")

plt.show()

#Q.4

from sympy import Point

P = Point(-4, 5)

# a) Scaling in x by 2
P1 = Point(P.x * 2, P.y)

# b) Reflection through y = x (swap coordinates)
P2 = Point(P.y, P.x)

# c) Translation in y by 7
P3 = Point(P.x, P.y + 7)

print("Original:", P)
print("Scaled:", P1)
print("Reflected:", P2)
print("Translated:", P3)

#Q.5
from sympy import Point, Triangle

A = Point(3, 0)
B = Point(0, 4)
C = Point(-3, 0)

triangle = Triangle(A, B, C)

# Area
area = triangle.area
print("Area:", area)

# Perimeter
perimeter = triangle.perimeter
print("Perimeter:", perimeter)

# Angles
angles = triangle.angles
print("Angles:", angles)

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