import numpy as np

rng = np.random.default_rng()  #(seed=1) is used to generate the same number every time

print(rng.integers(low=1, high=101,size=(2,2)))

# floating point numbers

np.random.seed(seed=0) #it used to store the same value form the uniform as  seed value,
                          # every time the seed value is asked show the same value for the seed value stored
print(np.random.uniform()) # uniform is used to select each value has equal chance  to be selected (uniform distribution)

print(np.random.uniform(low=-1, high=1))

print(np.random.uniform(low=-1, high=1, size=(3,2)))



array = np.array([1,2,3,4,5])
rng.shuffle(array)
print(array)

fruits=np.array(["🍎","🍌","🍒","🍊","🍍"])  #"apple🍎", "banana🍌", "cherry🍒","orange🍊","pineapple🍍"
fruit=rng.choice(fruits)
fruits=rng.choice(fruits,size=(3,3))
print(fruits)
print(fruit)