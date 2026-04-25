#slip - 3
#Q.1
import matplotlib.pyplot as plt

subjects = ["Mathematics", "English", "Biology", "Physics", "Chemistry"]
marks = [45, 35, 85, 50, 60]

plt.barh(subjects, marks, color='brown')

plt.xlabel("Marks")
plt.ylabel("Subjects")
plt.title("Horizontal Bar Graph of Marks")

plt.show()

#Q.2
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 100)
y = x**3 - 3*x + 2

plt.plot(x, y, color='maroon')

# Arrow lines (approximate direction)
plt.quiver(x, y, 1, 0)

plt.xlabel("x")
plt.ylabel("y")
plt.title("Graph of y = x^3 - 3x + 2")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-20, 20, 50)
y = np.linspace(-20, 20, 50)

X, Y = np.meshgrid(x, y)
Z = np.sqrt(X**2 + Y**2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X, Y, Z, color='red')

ax.set_title("Surface Plot of sqrt(x^2 + y^2)")

plt.show()

#Q.4

from sympy import Point, Line

L = Point(-5, 0)
M = Point(4, 0)
N = Point(9, 0)

# Check collinearity
print("Collinear:", Point.is_collinear(L, M, N))

# Line LN
line = Line(L, N)

# Slope
slope = line.slope
print("Slope:", slope)

# Equation
equation = line.equation()
print("Equation:", equation)

#Q.5

from sympy import Point, RegularPolygon

center = Point(0, 0)
polygon = RegularPolygon(center, 2, 5)

# Area
print("Area:", polygon.area)

# Perimeter
print("Perimeter:", polygon.perimeter)

# Centroid
print("Centroid:", polygon.centroid)

# Translate in y-direction by 4
translated = polygon.translate(0, 4)
print("Translated Polygon:", translated)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 20, 50)
y = np.sqrt(12*x)

# upper and lower branches
plt.plot(x, y)
plt.plot(x, -y)

plt.title("Parabola y^2 = 12x")
plt.xlabel("x")
plt.ylabel("y")

plt.grid()
plt.show()