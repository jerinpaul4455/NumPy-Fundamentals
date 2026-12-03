import numpy as np
from numpy.linalg import inv,det
#multiplication
a= np.array([[1,2,3],[4,5,6]])
b= np.array([[7,8],[9,10],[11,12]])

c =a@b
print(c)
x=np.matmul(a,b)
print(x)
y=np.dot(a,b)
print(y)

#inverse

a= np.array([[4,7],[2,6]])
inverse_a = inv(a)
print(inverse_a)

a= np.array([[4,6],[3,8]])
determinant = det(a)
print(int(determinant))


d = np.array([118.4,135.2])
e = np.array([[3,3.5],[3.2,3.6]])

x = np.matmul(d, inv(e))
print(x)

child,adult = np.matmul(d, inv(e))
print(int(child))
print(int(adult))
