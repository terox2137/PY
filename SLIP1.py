#slip - 1
#Q.1
import matplotlib.pyplot as plt

subjects = ["Mathematics", "English", "Biology", "Physics", "Chemistry"]
marks = [68, 45, 79, 56, 70]

plt.bar(subjects, marks, color='brown')

plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Student Marks Bar Graph")

plt.show()

#Q.2
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-10, 10, 100)
y = x**3 + 10*x - 5

plt.plot(x, y, 'r--')   # red dashed line

plt.xlabel("x")
plt.ylabel("y")
plt.title("Graph of y = x^3 + 10x - 5")

plt.grid()
plt.show()

#Q.3
import numpy as np
import matplotlib.pyplot as plt

from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-10, 10, 50)
y = np.linspace(-10, 10, 50)

X, Y = np.meshgrid(x, y)
Z = X**2 + Y**2

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, color='pink')

ax.set_title("Surface Plot of f(x,y) = x^2 + y^2")

plt.show()

#Q.4
from sympy import Point, Line

P = Point(7, 2)
Q = Point(1, 8)

# Distance
distance = P.distance(Q)
print("Distance:", distance)

# Line
line = Line(P, Q)

# Slope
slope = line.slope
print("Slope:", slope)

# Equation
equation = line.equation()
print("Equation:", equation)

#Q.5
from sympy import Point, Triangle

A = Point(2, 2)
B = Point(4, 2)
C = Point(3, 6)

triangle = Triangle(A, B, C)

# Centroid
centroid = triangle.centroid
print("Centroid:", centroid)

# Translation (x + 2)
A1 = A.translate(2, 0)
B1 = B.translate(2, 0)
C1 = C.translate(2, 0)

print("Translated Points:")
print(A1, B1, C1)

#Q.2
import matplotlib.pyplot as plt

# Original points
P = (4,3)
Q = (6,3)
R = (6,5)
S = (4,5)

x = [4,6,6,4,4]
y = [3,3,5,5,3]

# Reflection in x-axis
x1 = x
y1 = [-i for i in y]

# Reflection in y-axis
x2 = [-i for i in x]
y2 = y

plt.plot(x, y, color='blue', label='Original')
plt.plot(x1, y1, color='red', label='X-axis Reflection')
plt.plot(x2, y2, color='green', label='Y-axis Reflection')

# Axes
plt.axhline(0, color='black')
plt.axvline(0, color='black')

plt.legend()
plt.title("Polygon and Reflections")
plt.grid()

plt.show()