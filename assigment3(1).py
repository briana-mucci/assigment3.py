import csv
import matplotlib.pyplot as plt
import numpy as np

# Function 1: File I/O - Writing and Reading from a Text File
# Writes a list of numbers to a file and then reads them back as a list of integers.
def write_and_read_txt(filename, numbers):
    myfile = open(filename, 'w') #open file in write mode
    myfile.write(str(numbers)) #write the list of numbers to the file
    myfile.close() #close the file

    myfile = open(filename, 'r') #open file in read mode
    print(myfile.read()) #read and print the content of the file
    myfile.close() #close the file

numbers = [1, 2, 3, 4, 5] #example list of numbers
write_and_read_txt("numbers.text", numbers) #call the function with the example list

# Function 2: File I/O - Writing and Reading from a CSV File
# Writes a list of lists to a CSV file and reads it back.
def write_and_read_csv(filename, data):
    myfile = open(filename, 'w') #open file in write mode
    myfile.write(str(data)) #write the list of lists to the file
    myfile.close() #close the file

    myfile = open(filename, 'r') #open file in read mode
    print(myfile.read()) #read and print the content of the file
    myfile.close() #close the file

data = [[1, 2, 3], [4, 5, 6], [7, 8, 9]] #example list of lists
write_and_read_csv("data.csv", data) #call the function with the example list of lists

# Function 3: Reading an Array from a File
# Reads a space-separated array from a text file and converts it to a NumPy array.
def read_array_from_file(filename):
    myfile = open(filename, 'r') #open file in read mode
    file_contents = (myfile.read()) #read the content of the file
    myfile.close() #close the file

    values = file_contents.strip().split() #remove whitespace and split the content into individual pieces

    arr = np.array(values, dtype=int) #convert the list of strings to a NumPy array of integers

    return arr
array = read_array_from_file(r"C:\Users\Sergio.000\Documents\1 2 3 4 5.txt") #call the function with the file path

# Function 4: Plotting Data with plot() and show()
# This function plots a given list of numbers as a line graph.
def plot_data(x_values, y_values):
    plt.plot(x_values, y_values) #plot the data
    plt.xlabel('X-axis') #label for x-axis
    plt.ylabel('Y-axis') #label for y-axis
    plt.title('Line Graph') #title of the graph
    plt.show() #display the plot
    return
x_values = [1, 2, 3, 4, 5] #example x values
y_values = [2, 3, 5, 7, 11] #example y values
plot_data(x_values, y_values) #call the function with example values

# Function 5: Density Plot
# This function takes a list of numbers and plots a density plot.
def density_plot(data):
    plt.hist2d(data[:, 0], data[:, 1], bins = 50, density = True) #create a 2D histogram
    plt.colorbar(label = "Density") #add a color bar
    plt.xlabel('X-axis') #label for x-axis
    plt.ylabel('Y-axis') #label for y-axis
    plt.title('Density Plot') #title of the plot
    plt.show() #display the plot
    return
data = np.random.rand(1000, 2) #example data
density_plot(data) #call the function with example data