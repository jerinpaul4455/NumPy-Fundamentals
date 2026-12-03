import numpy as np

#scalar arithmetic  # it is a single value

array = np.array([1,2,3])

print(array)
print(array+1)
print(array-2)
print(array*3)
print(array/4)
print(array**5)

# vectorized math function   # it is a single dimension

array = np.array([1.01,2.5,3.89])

print(np.sqrt(array))
print(np.round(array))
print(np.floor(array))
print(np.ceil(array))
print(np.pi)


radii = np.array([1,2,3])
print(np.pi*radii**2)


#element-wise arithmetic  #operation between single elements two array

array1=np.array([1,2,3])
array2=np.array([4,5,6])

print(array1+array2)
print(array1-array2)
print(array1*array2)
print(array1/array2)
print(array1**array2)

# Comparison operator    # we can create boolean array, filter date and element wise comparison

scores = np.array([91,55,100,73,82,64])

print(scores==100)
print(scores>=60)
print(scores<60)

scores[scores > 60] = 0
print(scores)




