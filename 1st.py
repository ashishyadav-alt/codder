# write a python program to one set is some whole numbers and another set is rational numbers.then creat scatter plot to show the relation between whole numbers and rational numbers.
import matplotlib.pyplot as plt
import numpy as np
whole_num=[0,1,2,3,4,5]
rational_num=[3.5,0.5,1.5,2.5,5.5,6.5]
plt.scatter(whole_num,rational_num ,color='blue',marker='o')
plt.xlabel("whole_num")
plt.ylabel("rational_num")
plt.title(" whole numbers vs rational numbers")
plt.show()