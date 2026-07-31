import pandas as p

ds = p.read_csv('Pandas.py/car details v4.csv')
print(ds)
ds.info()


'''

info() method is used to display a concise
 summary of a Pandas DataFrame, including the number of rows, 
 columns, non-null values, data types, and memory usage.
 
 '''
print("  this static summary ")

print(ds.describe())

'''
describe() method generates descriptive statistics
 of a DataFrame, such as count, mean, standard deviation, minimum,
   maximum, and quartile values for numerical columns.

'''
'''

_____________________________________________________
 Term	        |     Meaning
_____________________________________________________
 count	      |       Number of non-null values
 mean	        |     Average value
 std	        |     Standard deviation
 min	        |     Smallest value
 25%	        |     First quartile (Q1)
 50%	        |     Median (Q2)
 75%	        |     Third quartile (Q3)
 max	        |     Largest value
-------------------------------------------------
'''