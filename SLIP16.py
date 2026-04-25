#slip - 16
#Q.1
import matplotlib.pyplot as plt

fruits = ["Mango", "Grapes", "Banana", "Other"]
students = [65, 30, 5, 20]

plt.pie(students, labels=fruits, autopct='%1.1f%%')

plt.title("Students Favorite Fruits")
plt.show()

#Q.2

import matplotlib.pyplot as plt

x = [2, 3]
y = [4, 6]

plt.plot(x, y, color='green', marker='o')

plt.xlabel("x")
plt.ylabel("y")
plt.title("Line Joining Two Points")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-15, 15, 50)
y = np.linspace(-15, 15, 50)

X, Y = np.meshgrid(x, y)
Z = -X**3 - Y**3

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_wireframe(X, Y, Z, color='brown')

ax.set_title("Wireframe Plot")

plt.show()

#Q.4

from sympy import Point, Polygon

A = Point(6,2)
B = Point(4,8)
C = Point(12,9)
D = Point(5,3)

poly = Polygon(A, B, C, D)

print("Area:", poly.area)
print("Perimeter:", poly.perimeter)

#Q.5

from sympy import Point, Triangle

P = Point(1,1)
Q = Point(5,1)
R = Point(5,5)

triangle = Triangle(P, Q, R)

# Area
print("Area:", triangle.area)

# Circumcircle
print("Circumcircle:", triangle.circumcircle)

# Right angle check
print("Right angled:", triangle.is_right())

# Scaling (x*2, y*4)
P1 = Point(P.x*2, P.y*4)
Q1 = Point(Q.x*2, Q.y*4)
R1 = Point(R.x*2, R.y*4)

print("Scaled Points:", P1, Q1, R1)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 80, 80)
y = np.sqrt(16*x)

plt.plot(x, y)
plt.plot(x, -y)

plt.title("Parabola y^2 = 16x")
plt.xlabel("x")
plt.ylabel("y")

plt.grid()
plt.show()