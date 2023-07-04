import pandas
import numpy

file = open("Bike Image Annotation Test V3.csv", "r")
data = pandas.read_csv(file)
# print(data.describe())

col = data["Duration (in seconds)"]
print(max(col))
print(numpy.std(col))