#slip - 20
#Q.1
import matplotlib.pyplot as plt

subjects = ["History", "Geography", "English", "Sociology", "Psychology"]
students = [168, 90, 195, 95, 46]

plt.pie(students, labels=subjects, autopct='%1.1f%%', radius=0.7)

plt.title("Students Distribution")
plt.show()

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(5, 10, 100)
y = x**2 + 5*x

plt.plot(x, y, linestyle=':')

plt.xlabel("x")
plt.ylabel("y")
plt.title("y = x^2 + 5x")

plt.grid()
plt.show()

#Q.3

from sympy import Point
import matplotlib.pyplot as plt

A = Point(1,1)
B = Point(1,6)
C = Point(6,1)
D = Point(6,6)

x = [A.x, B.x, C.x, D.x, A.x]
y = [A.y, B.y, C.y, D.y, A.y]

plt.plot(x, y, color='black')

plt.title("Quadrilateral ABCD")
plt.grid()
plt.show()

#Q.4

from sympy import Point

A = Point(1,1)
B = Point(1,4)
C = Point(4,1)
D = Point(4,4)

# Shearing
A1 = Point(A.x + 3*A.y, A.y + 7*A.x)
B1 = Point(B.x + 3*B.y, B.y + 7*B.x)
C1 = Point(C.x + 3*C.y, C.y + 7*C.x)
D1 = Point(D.x + 3*D.y, D.y + 7*D.x)

print("Sheared Points:", A1, B1, C1, D1)

#Q.5

from sympy import Matrix, Point

A = Matrix([-3, 5])
B = Matrix([3, 3])

T = Matrix([[1, 3],
            [4, 1]])

# Transform points
A1 = T * A
B1 = T * B

# Midpoint
mid = (A1 + B1)/2

print("Midpoint:", mid)

#Q.2

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 100, 100)
y = np.sqrt(32*x)

plt.plot(x, y)
plt.plot(x, -y)

plt.title("Parabola y^2 = 32x")
plt.xlabel("x")
plt.ylabel("y")

plt.grid()
plt.show()