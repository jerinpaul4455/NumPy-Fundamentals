import numpy as np

# filtering = refers to the process of selecting elements
#            from an array that match a given condition

ages = np.array([[21,17,19,20,16,30,18,65],
                 [39,22,15,99,18,19,20,21]])

print(ages)

teenagers = ages[ages < 18]
adults = ages[(ages >= 18)& (ages < 65)] # & and  | or (ages < 18)|(ages >= 65)
seniors = ages[ages>= 65]

print(teenagers)
print(adults)
print(seniors)

even = ages[ages % 2 == 0]
odd = ages[ages % 2 == 1] # ages[ages % 2 != 0]

print(even)
print(odd)

adult = np.where(ages >=18, ages,0)
print(adult)

