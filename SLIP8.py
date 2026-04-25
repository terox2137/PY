#slip - 8
#Q.1
import matplotlib.pyplot as plt

cities = ["Satara", "Dhule", "Nashik", "Nagpur", "Pune"]
temperature = [20, 32, 25, 40, 30]

plt.bar(cities, temperature, color='blue')

plt.xlabel("City")
plt.ylabel("Temperature (°C)")
plt.title("City Temperature Data")

plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-np.pi, np.pi, 100)
y = np.cos(x) + np.sin(x)

plt.plot(x, y, color='maroon', linestyle='--')

plt.xlabel("x")
plt.ylabel("y")
plt.title("y = cos(x) + sin(x)")

plt.grid()
plt.show()

#Q.3

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(0, 2*np.pi, 50)
y = np.linspace(0, 2*np.pi, 50)

X, Y = np.meshgrid(x, y)
Z = np.sin(np.sqrt(X**2 + Y**2))

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_wireframe(X, Y, Z, color='brown')

ax.set_title("Wireframe Plot")

plt.show()

#Q.4

from sympy import Point, Line

L = Point(2, 6)
M = Point(-2, 9)
N = Point(-3, -5)

# Check collinearity
print("Collinear:", Point.is_collinear(L, M, N))

# Distances
print("Distance LM:", L.distance(M))
print("Distance MN:", M.distance(N))
print("Distance LN:", L.distance(N))

# Slope of LM
line = Line(L, M)
print("Slope of LM:", line.slope)

#Q.5

from sympy import Point, RegularPolygon

center = Point(0, 0)
polygon = RegularPolygon(center, 6, 6)

# Area
print("Area:", polygon.area)

# Perimeter
print("Perimeter:", polygon.perimeter)

# Translation in x direction by 8
translated = polygon.translate(8, 0)
print("Translated Polygon:", translated)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

r = 9
theta = np.linspace(0, 2*np.pi, 100)

x = r * np.cos(theta)
y = r * np.sin(theta)

plt.plot(x, y)

plt.title("Circle x^2 + y^2 = 81")
plt.gca().set_aspect('equal')

plt.grid()
plt.show()