import numpy as np

array = np.array([1,2,3,4,5,6])
print(array)

reshaped=array.reshape(2,3)
#reshaped = np.reshape(array,(2,3))
print(reshaped)

reshaped[0][0]= 100
print(reshaped)
print(array)

#reshape, ravel will affect the original array

#revel will reshape multidimensional array to single dimensional array

array = np.array([[1,2,3],[4,5,6]])
print(array)

ravel =array.ravel()
print(ravel)

ravel[0] =200
print(array)
print(ravel)

flatten =array.flatten()
flatten[0] =300
print(flatten)
print(array)

#flatten create a new copy of data by updating original array will not be changed

#stacking

import numpy as np

array1 = np.array([1,2,3,4])
array2 = np.array([5,6,7,8])

print(np.hstack((array1,array2)))
print(np.vstack((array1,array2)))

print(np.concatenate((array1,array2)))

array3 = np.array([[1,2],[3,4]])

print(array3.T)
print(array3.T.T)


