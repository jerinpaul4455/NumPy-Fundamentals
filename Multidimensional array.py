import numpy as np

array = np.array('a') #zero dimensional array
print(array.ndim)  #  number of dimension

array= np.array(['A','B','C']) # one dimensional array
print(array.ndim)

array= np.array([['A','B','C'], ['D','E','F'], ['G','H','I']])   # two dimensional array
print(array.ndim)

array= np.array([[['A','B','C'], ['D','E','F'], ['G','H','I']],  # three dimensional array
                 [['J','K','L'], ['M','N','O'], ['P','Q','R']],
                 [['S','T','U'], ['V','W','X'], ['Y','Z','_']]])  # each list should contain same number of elements
print(array.ndim)
print(array.shape)   # 3layer,3rows, 3column

# we could go beyond 4,5,6... dimension

#print(array[0][0][0]) # chain indexing

print(array[0,0,0]) # multidimensional indexing is faster than chain
print(array[0,0,1])
print(array[1,1,1])

word = array[2,1,1] + array[0,2,2] + array[1,1,1]
print(word)