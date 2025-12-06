'''Graph that shows plotted points cubed from 1 to 5
Cube Numbers (First Five)
Author: Julian Perez
Date: 12/5/25
'''
import matplotlib.pyplot as plt

'''for this chart, simply plots points from 1 to 5. 
y_values is a list that cubes every value in the list x_values'''
x_values = [1, 2, 3, 4, 5]
y_values = [x**3 for x in x_values]

'''sets the style of the chart and plots the points with a linewidth of 3'''
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(x_values, y_values, linewidth=3)

'''Sets title and label names and font sizes for the title, labels, and tick parameters'''
ax.set_title("Cube Numbers (First Five)", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Cube of Value", fontsize=14)
ax.tick_params(labelsize=14)

'''Sets range of chart axes and ensures tick parameters are plain, not scientific notation.'''
ax.axis([1, 6, 0, 140])
ax.ticklabel_format(style='plain')

'''shows the graph'''
plt.show()