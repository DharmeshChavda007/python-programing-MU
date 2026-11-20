#Write a program to plot line bar histogram and pie charts using Python.
import matplotlib.pyplot as plt

# Sample data
subjects = ['Python', 'Java', 'DBMS', 'Maths', 'AI']
marks = [85, 75, 90, 65, 80]

# 1. Line Chart
plt.figure()
plt.plot(subjects, marks, marker='o')
plt.title("Line Chart")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

# 2. Bar Chart
plt.figure()
plt.bar(subjects, marks)
plt.title("Bar Chart")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

# 3. Histogram
plt.figure()
plt.hist(marks, bins=5, edgecolor='black')
plt.title("Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# 4. Pie Chart
plt.figure()
plt.pie(marks, labels=subjects, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()
