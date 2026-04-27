import matplotlib.pyplot as plt
import pandas as pd


x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]


plt.plot(x, y, marker='o', linestyle='-', color='b', label='Data Trend')



plt.xlabel('X')
plt.ylabel('Y')
plt.title('Graph')
plt.legend()


plt.show()   

