import numpy as np

array = np.array([[1,2,3,4],
                  [5,6,7,8],
                  [9,10,11,12],
                  [13,14,15,16]])

# array[start:end:step]
#row selection

print(array[0])
print(array[-1]) # gives the last row /reverse

print(array[0:3]) #it is exclusive not include the last row
print(array[1:4])

print(array[0:])
print(array[:])

print(array[0:4:2])
print(array[:4:2])
print(array[::2])

print(array[::-1])
print(array[::-2])

#column selection

#print(array[row,column])

print(array[:,0])
print(array[:,1])
print(array[:,2])
print(array[:,3])

print(array[:,-1])
print(array[:,-2])

#print(array[row:, column = start:end:step])

print(array[:,0:3])
print(array[:,1:4])
print(array[:,::2])
print(array[:,1::2])
print(array[:,::-1])
print(array[:,::-2])


#combining row and column

print(array[0:2,0:2])
print(array[0:2,2:4])
print(array[2:4,0:2]) #print(array[2:,0:2])
print(array[2:4,2:4])#print(array[2:,2:])








