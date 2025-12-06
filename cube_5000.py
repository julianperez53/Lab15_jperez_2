'''Graph that shows plotted points cubed from 1 to 5000
Cube Numbers (1 to 5000)
Author: Julian Perez
Date: 12/5/25
'''
import matplotlib.pyplot as plt

'''for this chart, plots points from 1 to 5000. 
y_values is a list that cubes every value in the list x_values'''
x_values = range(1, 5001)
y_values = [x**3 for x in x_values]

'''sets the style of the chart and plots the points with a linewidth of 3'''
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(x_values, y_values, linewidth=3)

'''Sets title and label names and font sizes for the title, labels, and tick parameters'''
ax.set_title("Cube Numbers (1 to 5000)", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Cube of Value", fontsize=14)
ax.tick_params(labelsize=10)

'''Sets range of chart axes and ensures tick parameters are plain, not scientific notation.'''
ax.axis([0, 5100, 0, 140_000_000_000])
ax.ticklabel_format(style='plain')

'''shows the graph'''
plt.show()