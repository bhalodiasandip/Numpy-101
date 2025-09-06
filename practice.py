import numpy as np
# print(np.__version__)

#Mask: Mask is used to filter elements that satisfy a condition. It return only true elements.
# arr = np.array([2, 7, 1, 4, 9, 3, 4, 8, 6])
# mask = np.array([True, False, False, True, True, False, False, False, True])
# print(arr[mask])

# Mask Usage with condition
# arr = np.array([2, 7, 1, 4, 9, 3, 4, 8, 6])
# print(arr[arr % 2 == 1])

# Q. Create a 1D array of numbers from 0 to 9
# arr = np.arange(10)
# print(arr)

# Q. Create a 3×3 numpy array of all True’s
# arr = np.full((3, 3), True, dtype=bool)
# print(arr)

# Q. Extract all odd numbers from arr
# arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
# print(arr[arr % 2 == 1])

# Q. Replace all odd numbers in arr with -1
# arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
# arr[arr % 2 == 1] = -1

# Q. Replace all odd numbers in arr with -1 without changing arr
# arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
# out = np.where(arr % 2 == 1, -1, arr)
# print(out)
# print(arr)

# Q. Convert a 1D array to a 2D array with 2 rows
# arr = np.arange(10)
# print(arr.reshape(2, -1)) # Setting to -1 automatically decides the number of cols, Rows will be 2

#Q. Stack arrays a and b vertically
# a = np.arange(10).reshape(2,-1)
# b = np.arange(30, 40).reshape(2,-1)
# Method 1:
# c = np.concatenate([a, b], axis=0)
# print(c)
# Method 2:
# c = np.vstack([a, b])
# print(c)
# Method 3:
# c = np.r_[a, b]
# print(c)

# # Q. Stack the arrays a and b horizontally.
# a = np.arange(10).reshape(2,-1)
# b = np.arange(30, 40).reshape(2,-1)
# # Answers
# # Method 1:
# c = np.concatenate([a, b], axis=1)
# # Method 2:
# c = np.hstack([a, b])
# # Method 3:
# c = np.c_[a, b]
# #> array([[0, 1, 2, 3, 4, 1, 1, 1, 1, 1],
# #>        [5, 6, 7, 8, 9, 1, 1, 1, 1, 1]])
# print(c)

# arr = np.array([[1, 2, 3],
#                 [4, 5, 6]])
# print(np.sum(arr, axis=1))

# Q. How to generate custom sequences in numpy without hardcoding?
# a = np.array([1,2,3])
# print(np.repeat(a, 3))
# print(np.tile(a, 3))
# c = np.r_[np.repeat(a, 3), np.tile(a, 3)]
# print(c)

# Q. Get the common items between a and b
# a = np.array([1,2,3,2,3,4,3,4,5,6])
# b = np.array([7,2,10,2,7,4,9,4,9,8])
# c = np.intersect1d(a,b)
# print(c)

# Q. From array a remove all items present in array b
# a = np.array([1,2,3,4,5])
# b = np.array([5,6,7,8,9])
# # From 'a' remove all of 'b'
# c= np.setdiff1d(a,b)
# print(c)

# Q. Get the positions where elements of a and b match
# a = np.array([1,2,3,2,3,4,3,4,5,6])
# b = np.array([7,2,10,2,7,4,9,4,9,8])
# c = np.where(a == b) # gives index where element value are same
# print(c)

# Q. Get all items between 5 and 10 from a
# a = np.arange(15)
# Method 1
# index = np.where((a >= 5) & (a <= 10))
# c = a[index]
# Method 2:
# index = np.where(np.logical_and(a>=5, a<=10))
# c = a[index]
# print(c)
# #> (array([6, 9, 10]),)
# Method 3: (thanks loganzk!)
# print(a[(a >= 5) & (a <= 10)])

# Q. How to make a python function that handles scalars to work on numpy arrays?
# def maxx(x, y):
#     """Get the maximum of two items"""
#     if x >= y:
#         return x
#     else:
#         return y
# pair_max = np.vectorize(maxx, otypes=[float])
# a = np.array([5, 7, 9, 8, 6, 4, 5])
# b = np.array([6, 3, 4, 8, 9, 7, 1])
# c= pair_max(a, b) #can be apply more then 2 array also I check with chatgpt.
# print(c)

# Q. How to swap two columns in a 2d numpy array?
# arr = np.arange(9).reshape(3,3)
# print(arr)
# c=arr[:, [1,0,2]]
# print(c)
# Below is explaination of above code
# : means all rows
# [1, 0, 2] means you want to reorder the columns:
# Take column 1 first
# Then column 0
# Then column 2
# So you are swapping column 0 and column 1.

# # Q. How to swap two rows in a 2d numpy array?
# arr = np.arange(9).reshape(3,3)
# # Solution
# c = arr[[1,0,2], :]
# print(c)
# arr[:, [1, 0, 2]]	Reorders columns
# arr[[1, 0, 2], :]	Reorders rows

# # Q. How to reverse the rows of a 2D array?
# arr = np.arange(9).reshape(3,3)
# # # Solution
# print(arr)
# print(arr[::-1])

# # Q. How to reverse the columns of a 2D array?
# arr = np.arange(9).reshape(3,3)
# print(arr)
# print(arr[:, ::-1])

# Q. How to create a 2D array containing random floats between 5 and 10?
# Solution Method 1:
# rand_arr = np.random.randint(low=5, high=10, size=(5,3)) + np.random.random((5,3))
# print(rand_arr)
# np.random.randint(low=5, high=10, size=(5,3)) # This part generate 3 X 5 whole number
# np.random.random((5,3)) # This part generate 3 X 5 float like 0.475
# Solution Method 2:
# rand_arr = np.random.uniform(5,10, size=(5,3))
# print(rand_arr)

# How to print only 3 decimal places in python numpy array?
# rand_arr = np.random.random((5,3))
# # Create the random array
# rand_arr = np.random.random([5,3])
# # Limit to 3 decimal places
# np.set_printoptions(precision=3)
# c=rand_arr[:4]
# print(c)

# Q. Pretty print rand_arr by suppressing the scientific notation (like 1e10)
# np.random.seed(100)
# rand_arr = np.random.random([3,3])/1e3
# print(rand_arr)
# np.random.seed(101)
# rand_arr = np.random.random([3,3])/1e3
# print(rand_arr)
# np.random.seed(100)
# rand_arr = np.random.random([3,3])/1e3
# print(rand_arr)
# np.random.seed(100) sets the RNG's starting point to seed = 100.
# If you set it to np.random.seed(101), you'll get a different, but consistent sequence of numbers each run.

# Q. How to limit the number of items printed in output of numpy array?
# np.set_printoptions(threshold=14)
# a = np.arange(15)
# print(a)

# Q. How to print the full numpy array without truncating
# np.set_printoptions(threshold=6)
# a = np.arange(15)
# print(a)
# # Solution
# np.set_printoptions(threshold=np.inf)  #this will reduce the effect of threshold and print full array
# print(a)

# Q. How to import a dataset with numbers and texts keeping the text intact in python numpy?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris = np.genfromtxt(url, delimiter=',', dtype='object') # also check with dtype='float'
# # print(iris)
# names = ('sepallength', 'sepalwidth', 'petallength', 'petalwidth', 'species')
# print(iris[:3])


# Q. How to extract a particular column from 1D array of tuples?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris_1d = np.genfromtxt(url, delimiter=',', dtype=None)
# # print(iris_1d.shape)
# # Solution:
# species = np.array([row[4] for row in iris_1d])
# # print(species)
# print(species[:5])

# Q. How to convert a 1d array of tuples to a 2d numpy array?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris_1d = np.genfromtxt(url, delimiter=',', dtype=None)
# Solution:
# Method 1: Convert each row to a list and get the first 4 items
# iris_2d = np.array([row.tolist()[:4] for row in iris_1d])
# print(iris_2d[:4])
# Alt Method 2: Import only the first 4 columns from source url
# iris_2d = np.genfromtxt(url, delimiter=',', dtype='float', usecols=[0,1,2,3])
# iris_2d[:4] #this will only fetch first 4 items in array

# Q. How to compute the mean, median, standard deviation of a numpy array?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# sepallength = np.genfromtxt(url, delimiter=',', dtype='float', usecols=[0])
# # # Solution
# mu, med, sd = np.mean(sepallength), np.median(sepallength), np.std(sepallength)
# print(mu, med, sd)

# Q. How to normalize an array so the values range exactly between 0 and 1?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# sepallength = np.genfromtxt(url, delimiter=',', dtype='float', usecols=[0])
# # # Solution
# Smax, Smin = sepallength.max(), sepallength.min()
# S = (sepallength - Smin)/(Smax - Smin)
# print(S)
# # or 
# S = (sepallength - Smin)/np.ptp(sepallength)  # np.ptp() stands for Peak To Peak, i.e. max - min
# print(S)

# Q. How to compute the softmax score?
# Softmax is a function that takes a vector of numbers and converts them into probabilities that sum of every items is 1.
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris = np.genfromtxt(url, delimiter=',', dtype='object')
# sepallength = np.array([float(row[0]) for row in iris])
# print(sepallength)
# # Solution
# def softmax(x):
#     """Compute softmax values for each sets of scores in x.
#     https://stackoverflow.com/questions/34968722/how-to-implement-the-softmax-function-in-python"""
#     e_x = np.exp(x - np.max(x))    
#     return e_x / e_x.sum(axis=0)
# print(softmax(sepallength))
# print(np.exp(-1))
# # Solution: 2
# For better solution we can use readymade scipy function. in numpy there is no any readymade function.
# from scipy.special import softmax
# print(softmax(sepallength))

# Q. How to find the percentile scores of a numpy array?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# sepallength = np.genfromtxt(url, delimiter=',', dtype='float', usecols=[0])
# # Solution
# print(np.percentile(sepallength, q=[5, 95]))

# Q. How to insert values at random positions in an array?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris_2d = np.genfromtxt(url, delimiter=',', dtype='object')
# # Method 1
# i, j = np.where(iris_2d)
# # i, j contain the row numbers and column numbers of 600 elements of iris_x
# np.random.seed(100)
# iris_2d[np.random.choice((i), 20), np.random.choice((j), 20)] = np.nan
# # Method 2
# np.random.seed(100)
# iris_2d[np.random.randint(150, size=20), np.random.randint(4, size=20)] = np.nan 
# # iris_2d[rows, cols] If rows and cols are arrays of the same length, NumPy pairs them elementwise. So (rows[0], cols[0]), (rows[1], cols[1])
# # Print first 10 rows
# print(iris_2d[:100])



# Q. How to find the position of missing values in numpy array?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris_2d = np.genfromtxt(url, delimiter=',', dtype='float', usecols=[0,1,2,3])
# iris_2d[np.random.randint(150, size=20), np.random.randint(4, size=20)] = np.nan
# # Solution
# print("Number of missing values: \n", np.isnan(iris_2d[:, 0]).sum())
# print("Position of missing values: \n", np.where(np.isnan(iris_2d[:, 0])))

# Q. How to filter a numpy array based on two or more conditions?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris_2d = np.genfromtxt(url, delimiter=',', dtype='float', usecols=[0,1,2,3])
# # Solution
# condition = (iris_2d[:, 2] > 1.5) & (iris_2d[:, 0] < 5.0)
# print(iris_2d[condition])


# Q. How to drop rows that contain a missing value from a numpy array?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris_2d = np.genfromtxt(url, delimiter=',', dtype='float', usecols=[0,1,2,3])
# iris_2d[np.random.randint(150, size=20), np.random.randint(4, size=20)] = np.nan
# # Solution
# # No direct numpy function for this.
# # Method 1:
# any_nan_in_row = np.array([~np.any(np.isnan(row)) for row in iris_2d])
# print(iris_2d[any_nan_in_row][:5])

# # Method 2: (By Rong)
# print(iris_2d[np.sum(np.isnan(iris_2d), axis = 1) == 0][:5])


# Q. How to find the correlation between two columns of a numpy array?
# Find the correlation between SepalLength(1st column) and PetalLength(3rd column) in iris_2d
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris = np.genfromtxt(url, delimiter=',', dtype='float', usecols=[0,1,2,3])
# Solution 1
# np.corrcoef(iris[:, 0], iris[:, 2])[0, 1]
# print(np.corrcoef(iris[:, 0], iris[:, 2])[0, 1])
# Solution 2
# from scipy.stats import pearsonr  
# corr, p_value = pearsonr(iris[:, 0], iris[:, 2])
# print(corr)
# Correlation coef indicates the degree of linear relationship between two numeric variables.
# It can range between -1 to +1.
# What is Correlation?
# Correlation measures the strength and direction of a relationship between two variables.
# It answers questions like:
# Do variables increase together?
# Does one increase when the other decreases?
# Are they unrelated?
# r value	    Meaning
# 1.0	        Perfect positive correlation
# 0.0	        No correlation
# -1.0	        Perfect negative correlation


# Q. How to find if a given array has any null values?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris_2d = np.genfromtxt(url, delimiter=',', dtype='float', usecols=[0,1,2,3])
# print(np.isnan(iris_2d).any())

# Q. How to replace all missing values with 0 in a numpy array?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris_2d = np.genfromtxt(url, delimiter=',', dtype='float', usecols=[0,1,2,3])
# iris_2d[np.random.randint(150, size=20), np.random.randint(4, size=20)] = np.nan
# # Solution
# iris_2d[np.isnan(iris_2d)] = 0
# print(iris_2d)

# Q.How to find the count of unique values in a numpy array?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris = np.genfromtxt(url, delimiter=',', dtype='object')
# names = ('sepallength', 'sepalwidth', 'petallength', 'petalwidth', 'species')
# # Solution
# # Extract the species column as an array
# species = np.array([row.tolist()[4] for row in iris])
# # Get the unique values and the counts
# print(np.unique(species, return_counts=True))

# Q. How to convert a numeric to a categorical (text) array?
# Bin the petal length (3rd) column of iris_2d to form a text array, such that if petal length is:
# Less than 3 --> 'small'
# 3-5 --> 'medium'
# '>=5 --> 'large'
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris = np.genfromtxt(url, delimiter=',', dtype='object')
# names = ('sepallength', 'sepalwidth', 'petallength', 'petalwidth', 'species')
# # Bin petallength 
# petal_length_bin = np.digitize(iris[:, 2].astype('float'), [0, 3, 5, 10])
# # Map it to respective category
# label_map = {1: 'small', 2: 'medium', 3: 'large', 4: np.nan}
# petal_length_cat = [label_map[x] for x in petal_length_bin]
# # View
# print(petal_length_cat[:101])

# Q. How to create a new column from existing columns of a numpy array?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris_2d = np.genfromtxt(url, delimiter=',', dtype='object')
# # Solution
# # Compute volume
# sepallength = iris_2d[:, 0].astype('float')
# petallength = iris_2d[:, 2].astype('float')
# volume = (np.pi * petallength * (sepallength**2))/3
# # Introduce new dimension to match iris_2d's
# volume = volume[:, np.newaxis]
# # # Add the new column
# out = np.hstack([iris_2d, volume])
# # # View
# print(out[:4])

# print(np.random.random(150))
# Q. How to do probabilistic sampling in numpy?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris = np.genfromtxt(url, delimiter=',', dtype='object')
# # Solution
# # Get the species column
# species = iris[:, 4]
# # Approach 1: Generate Probablistically
# # np.random.seed(100)
# # a = np.array(['Iris-setosa', 'Iris-versicolor', 'Iris-virginica'])
# # species_out = np.random.choice(a, 10, p=[0.5, 0.25, 0.25])
# # print(species_out)
# # Approach 2: Probablistic Sampling (preferred)
# np.random.seed(100)
# probs = np.r_[np.linspace(0, 0.500, num=50), np.linspace(0.501, .750, num=50), np.linspace(.751, 1.0, num=50)]
# # print(probs)
# index = np.searchsorted(probs, np.random.random(150))
# species_out = species[index]
# print(np.unique(species_out, return_counts=True))
# Approach 2 is preferred because it creates an index variable that can be used to sample 2d tabular data.


# # Q. How to get the second largest value of an array when grouped by another array?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris = np.genfromtxt(url, delimiter=',', dtype='object')
# # Solution
# # Get the species and petal length columns
# petal_len_setosa = iris[iris[:, 4] == b'Iris-setosa', [2]].astype('float')
# print(petal_len_setosa)
# # Get the second last value
# print(np.unique(np.sort(petal_len_setosa))[-2])


# # Q.How to sort a 2D array by a column
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris = np.genfromtxt(url, delimiter=',', dtype='object')
# # print(iris[:,0])
# # print(iris[:,0].argsort())
# print(iris[iris[:,0].argsort()][:20])

# # Q.How to find the most frequent value in a numpy array?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris = np.genfromtxt(url, delimiter=',', dtype='object')
# # # Solution:
# vals, counts = np.unique(iris[:, 2], return_counts=True)
# print(vals)
# print(counts)
# # print(np.argmax(counts))
# print(vals[np.argmax(counts)])  #np.argmax() gives the index of the max value


# Q. How to find the position of the first occurrence of a value greater than a given value?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris = np.genfromtxt(url, delimiter=',', dtype='object')
# print(np.argwhere(iris[:, 3].astype(float) > 1.0)[0][0])


# Q.How to replace all values greater than a given value to a given cutoff?
# np.set_printoptions(precision=2)
# np.random.seed(100)
# a = np.random.uniform(1,50, 20)
# # # Solution 1: Using np.clip
# print(np.clip(a, a_min=10, a_max=30))
# # # Solution 2: Using np.where
# print(np.where(a < 10, 10, np.where(a > 30, 30, a)))


# Q. How to get the positions of top n values from a numpy array?
# np.random.seed(100)
# a = np.random.uniform(1,50, 20)
# # Solution:
# #> [18 7 3 10 15]
# # Solution 2:
# # np.argpartition(-a, 5)[:5]
# #> [15 10  3  7 18]
# # Below methods will get you the values.
# # Method 1:
# print(a[a.argsort()][-5:])
# # Method 2:
# print(np.sort(a)[-5:])
# # Method 3:
# print(np.partition(a, kth=-5)[-5:])
# # Method 4:
# print(a[np.argpartition(-a, 5)][:5])


# Q. Fancy Indexing in Numpy
# a = np.array([3, 4, 6, 8, 9, 10])
# b = np.array([2, 3, 1, 2, 44, 1])
# print("Original b:", b)
# # Do fancy indexing
# selected = b[a == 9] #Fetch value of b according a. so answer is 44 in this case.
# print("Selected:", selected)
# # Print b again to see if it changed, Not changed actually. 
# print("After indexing, b:", b)


# Q.How to compute the row wise counts of all possible values in an array?
# Compute the counts of unique values row-wise.
# np.random.seed(100)
# arr = np.random.randint(1,11,size=(6, 10))
# # # print(arr)
# def counts_of_all_values_rowwise(arr2d):
#     # Unique values and its counts row wise
#     num_counts_array = [np.unique(row, return_counts=True) for row in arr2d]
#     # print(num_counts_array)
#     # print(np.unique(arr2d))
#     # Counts of all values row wise
#     return([[int(b[a==i][0]) if i in a else 0 for i in np.unique(arr2d)] for a, b in num_counts_array])
# # print(counts_of_all_values_rowwise(arr))
# # #> [ 1  2  3  4  5  6  7  8  9 10]
# # #> [[1, 0, 2, 1, 1, 1, 0, 2, 2, 0],
# # #>  [2, 1, 3, 0, 1, 0, 1, 0, 1, 1],
# # #>  [0, 3, 0, 2, 3, 1, 0, 1, 0, 0],
# # #>  [1, 0, 2, 1, 0, 1, 0, 2, 1, 2],
# # #>  [2, 2, 2, 0, 0, 1, 1, 1, 1, 0],
# # #>  [1, 1, 1, 1, 1, 2, 0, 0, 2, 1]]
# # # Example 2:
# arr = np.array([np.array(list('bill clinton')), np.array(list('narendramodi')), np.array(list('jjayalalitha'))])
# print(arr)
# print(counts_of_all_values_rowwise(arr))


# Q.How to convert an array of arrays into a flat 1d array?
# arr1 = np.arange(3)
# arr2 = np.arange(3,7)
# arr3 = np.arange(7,10)
# array_of_arrays = np.array([arr1, arr2, arr3], dtype=object)
# print('array_of_arrays: ', array_of_arrays)
# # Solution 1
# arr_2d = np.array([a for arr in array_of_arrays for a in arr])
# print(arr_2d)
# # Solution 2:
# arr_2d = np.concatenate(array_of_arrays)
# print(arr_2d)


# # broadcasting sum
# A = np.array([[10],
#               [20],
#               [30],
#               [40]])
# print("A shape:", A.shape)
# print("A:\n", A)
# # B is shape (1, 3)
# B = np.array([[1, 2, 3]])
# print("\nB shape:", B.shape)
# print("B:\n", B)
# # Broadcasting: A (4,1) + B (1,3) -> result shape (4,3)
# C = A + B
# print("\nResult C = A + B")
# print("C shape:", C.shape)
# print("C:\n", C)

# # Q.51. How to generate one-hot encodings for an array in numpy?
# np.random.seed(101)
# arr = np.random.randint(1,4, size=7)
# print(arr)
# #> array([2, 3, 2, 2, 2, 1])
# # Solution:
# def one_hot_encodings(arr):
#     uniqs = np.unique(arr)
#     out = np.zeros((arr.shape[0], uniqs.shape[0]))
#     for i, k in enumerate(arr):        
#         col = np.where(uniqs == k)[0][0]  # Find column index based on unique values        
#         out[i, col] = 1
#     return out
# print(one_hot_encodings(arr))
# #> array([[ 0.,  1.,  0.],
# #>        [ 0.,  0.,  1.],
# #>        [ 0.,  1.,  0.],
# #>        [ 0.,  1.,  0.],
# #>        [ 0.,  1.,  0.],
# #>        [ 1.,  0.,  0.]])
# # Method 2:
# print(arr[:, None])
# print(np.unique(arr))
# print((arr[:, None] == np.unique(arr)).view(np.int8)) # Please first understand about broadcasting comparision


# Q.How to create row numbers grouped by a categorical variable?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# species = np.genfromtxt(url, delimiter=',', dtype='str', usecols=4)
# species_small = np.sort(np.random.choice(species, size=20))
# print(species_small)
# print([i for val in np.unique(species_small) for i, grp in enumerate(species_small[species_small==val])])


# mask: this explainatin help to understand below example
# arr = np.array([3, 7, 1, 9])
# mask = np.array([False, True, False, True])
# result = arr[mask]   # result: [7 9]

# arr = np.array([3, 7, 1, 9])
# mask = arr > 5
# print(mask, mask.dtype)
# # [False  True False  True] bool

# Q. How to create groud ids based on a given categorical variable?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# species = np.genfromtxt(url, delimiter=',', dtype='str', usecols=4)
# np.random.seed(100)
# species_small = np.random.choice(species, size=20)
# print(species_small)
# output = [np.argwhere(np.unique(species_small) == s).tolist()[0][0] for val in np.unique(species_small) for s in species_small[species_small==val]]
# print(output)

# If you seem above example hard to understand. here I find some help from chatgpt. how output works
# output = []
# for val in ['Iris-setosa', 'Iris-versicolor', 'Iris-virginica']:
#     for s in species_small[species_small == val]:
#         index = np.argwhere(np.unique(species_small) == s).tolist()[0][0]
#         output.append(index)



# Q. How to rank items in an array using numpy?
# np.random.seed(10)
# a = np.random.randint(20, size=10)
# print('Array: ', a)
# # Solution
# print(a.argsort())
# print(a.argsort().argsort())
# print(a.argsort(kind='stable').argsort(kind='stable'))
# print('Array: ', a)

# argsort() returns the indices that would sort the array in ascending order.
# Original index:   0  1  2  3  4  5  6  7  8  9
# Array values:     9  4 15  0 17 16 17  8  9  0
# Sorted values:    0  0  4  8  9  9 15 16 17 17
# Sorted indices:   3  9  1  7  0  8  2  5  4  6
# a.argsort()
# → array([3, 9, 1, 7, 0, 8, 2, 5, 4, 6])
# Second argsort()
# Now we take that "sorted indices" array and argsort() it again.
# This gives the rank of each element in the original array — i.e., the position of each element in the sorted order.
# [3, 9, 1, 7, 0, 8, 2, 5, 4, 6]
# Second argsort: find where each index is located:
# index 0 → position 4
# index 1 → position 2
# index 2 → position 6
# index 3 → position 0
# index 4 → position 8
# index 5 → position 7
# index 6 → position 9
# index 7 → position 3
# index 8 → position 5
# index 9 → position 1
# so final output
# [4 2 6 0 8 7 9 3 5 1]


# # Q.How to rank items in a multidimensional array using numpy?
# np.random.seed(10)
# a = np.random.randint(20, size=[2,5])
# print(a)
# # Solution
# print(a.ravel().argsort().argsort().reshape(a.shape))
# # .ravel() returns a flattened (1D) view of the array without copying data.


# Q.How to find the maximum value in each row of a numpy array 2d?
# np.random.seed(100)
# a = np.random.randint(1,10, [5,3])
# print(a)
# # Solution 1
# print(np.amax(a, axis=1))
# # Solution 2
# print(np.apply_along_axis(np.max, arr=a, axis=1))
# #> array([9, 8, 6, 3, 9])


# Q.How to compute the min-by-max for each row for a numpy array 2d?
# np.random.seed(100)
# a = np.random.randint(1,10, [5,3])
# print(a)
# # Solution
# print(np.apply_along_axis(lambda x: np.min(x)/np.max(x), arr=a, axis=1))


# Q.How to find the duplicate records in a numpy array?
# Find the duplicate entries (2nd occurrence onwards) in the given numpy array and mark them as True. First time occurrences should be False.

# np.random.seed(200)
# a = np.random.randint(0, 5, 10)
# print(a)
# ## Solution
# # There is no direct function to do this as of 1.13.3
# # Create an all True array
# out = np.full(a.shape[0], True)
# # print(out)
# # Find the index positions of unique elements
# print(np.unique(a, return_index=True))
# unique_positions = np.unique(a, return_index=True)[1]
# print(unique_positions)
# # Mark those positions as False
# out[unique_positions] = False
# print(out)


# # Q.How to find the grouped mean in numpy?
# url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
# iris = np.genfromtxt(url, delimiter=',', dtype='object')
# names = ('sepallength', 'sepalwidth', 'petallength', 'petalwidth', 'species')

# Solution - 1
# No direct way to implement this. Just a version of a workaround.
# numeric_column = iris[:, 1].astype('float')  # sepalwidth
# grouping_column = iris[:, 4]  # species
# # List comprehension version
# print([[group_val, numeric_column[grouping_column==group_val].mean()] for group_val in np.unique(grouping_column)])
# # For Loop version
# output = []
# for group_val in np.unique(grouping_column):
#     output.append([group_val, numeric_column[grouping_column==group_val].mean()])
# print(output)


# # Q.How to convert a PIL image to numpy array?
# from io import BytesIO
# from PIL import Image
# import requests
# URL = 'https://upload.wikimedia.org/wikipedia/commons/8/8b/Denali_Mt_McKinley.jpg'
# # ✅ Add headers so server thinks we are a browser
# headers = {
#     "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
#                   "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
# }
# response = requests.get(URL, headers=headers)
# response.raise_for_status()  # will now succeed ✅
# # Open as image
# I = Image.open(BytesIO(response.content))
# # Resize
# I = I.resize((150, 150))
# # Convert to numpy array
# arr = np.asarray(I)
# # Convert back to Image
# im = Image.fromarray(np.uint8(arr))
# im.show()


# # Q.How to drop all missing values from a numpy array?
# a = np.array([1,2,3,np.nan,5,6,7,np.nan])
# print(a[~np.isnan(a)])


# # before go below example explain this.
# city_a = np.array([10, 20])  # (x, y) coords
# city_b = np.array([13, 24])
# distance = np.linalg.norm(city_b - city_a)
# print(distance)  # ~5.0 units

# # Q.How to compute the euclidean distance between two arrays?
# a = np.array([1,2,3,4,5])
# b = np.array([4,5,6,7,8])
# # Solution
# dist = np.linalg.norm(a-b)
# print(dist)


# Q.63. How to find all the local maxima (or peaks) in a 1d array?
# a = np.array([1, 3, 7, 1, 2, 6, 0, 1])
# print(a)
# doublediff = np.diff(np.sign(np.diff(a)))
# print(np.diff(a))
# print(np.sign(np.diff(a)))
# print(doublediff)
# peak_locations = np.where(doublediff == -2)[0] + 1
# print(peak_locations)


# # Q. 64. How to subtract a 1d array from a 2d array, where each item of 1d array subtracts from respective row?
# a_2d = np.array([[3,3,3],[4,4,4],[5,5,5]])
# b_1d = np.array([1,2,3])
# # Solution
# print(b_1d[:,None])
# print(a_2d - b_1d[:,None])


# Q. 65. How to find the index of n'th repetition of an item in an array
# Q. Find the index of 5th repetition of number 1 in x
# x = np.array([1, 2, 1, 1, 3, 4, 3, 1, 1, 2, 1, 1, 2])
# n = 5
# # Solution 1: List comprehension
# print([i for i, v in enumerate(x) if v == 1][n-1])
# # Solution 2: Numpy version
# np.where(x == 1)[0][n-1]
# #> 8


# # Q. 66. How to convert numpy's datetime64 object to datetime's datetime object?
# dt64 = np.datetime64('2018-02-25 22:10:10')
# # Solution
# from datetime import datetime
# print(dt64.tolist())
# # or
# print(dt64.astype(datetime))
# # datetime.datetime(2018, 2, 25, 22, 10, 10)


# Q. 67. How to compute the moving average of a numpy array?
# Q. Compute the moving average of window size 3, for the given 1D array.
# Source: https://stackoverflow.com/questions/14313510/how-to-calculate-moving-average-using-numpy
# def moving_average(a, n=3) :
#     ret = np.cumsum(a, dtype=float)    
#     ret[n:] = ret[n:] - ret[:-n]    
#     print(ret)    
#     return ret[n - 1:] / n
# np.random.seed(100)
# Z = np.random.randint(10, size=10)
# # print('array: ', Z)
# # Method 1
# print(moving_average(Z, n=3).round(2))
# # Method 2:  # Thanks AlanLRH!
# # np.ones(3)/3 gives equal weights. Use np.ones(4)/4 for window size 4.
# print(np.convolve(Z, np.ones(3)/3, mode='valid'))

# #> array:  [8 8 3 7 7 0 4 2 5 2]
# #> moving average:  [ 6.33  6.    5.67  4.67  3.67  2.    3.67  3.  ]


# Q.68 How to create a numpy array sequence given only the starting point, length and the step?
# Q. Create a numpy array of length 10, starting from 5 and has a step of 3 between consecutive numbers
# length = 10
# start = 5
# step = 3
# def seq(start, length, step):
#     end = start + (step*length)
#     return np.arange(start, end, step)
# print(seq(start, length, step))


# # Q.69. How to fill in missing dates in an irregular series of numpy dates?
# # Q. Given an array of a non-continuous sequence of dates. Make it a continuous sequence of dates, by filling in the missing dates.
# dates = np.arange(np.datetime64('2018-02-01'), np.datetime64('2018-02-25'), 2)
# print(len(dates))
# print(len(np.diff(dates)))
# # Solution ---------------
# filled_in = np.array([np.arange(date, (date+d)) for date, d in zip(dates, np.diff(dates))]).reshape(-1)
# # add the last day
# print(filled_in)
# output = np.hstack([filled_in, dates[-1]])
# print(output)
# For loop version -------
# out = []
# for date, d in zip(dates, np.diff(dates)):
#     out.append(np.arange(date, (date+d)))
# filled_in = np.array(out).reshape(-1)
# # add the last day
# output = np.hstack([filled_in, dates[-1]])



# Q.70. How to create strides from a given 1D array?
# Q. From the given 1d array arr, generate a 2d matrix using strides, with a window length of 4 and strides of 2, like [[0,1,2,3], [2,3,4,5], [4,5,6,7]..]
# For better understand before jump to example ask chatgpt about stride formula and how it works.
# def gen_strides(a, stride_len=5, window_len=5):
#     n_strides = ((a.size-window_len)//stride_len) + 1
#     print(n_strides)
#     # return np.array([a[s:(s+window_len)] for s in np.arange(0, a.size, stride_len)[:n_strides]])        
#     return np.array([a[s:(s+window_len)] for s in np.arange(0, n_strides*stride_len, stride_len)])
# # print(np.arange(15))
# print(gen_strides(np.arange(15), stride_len=2, window_len=4))

# #numpy-2 version solution modified.
# from numpy.lib.stride_tricks import sliding_window_view
# def gen_strides_np2(a, stride_len=2, window_len=4):
#     # 1. Get all possible sliding windows (stride = 1 by default)
#     windows = sliding_window_view(a, window_shape=window_len)  
#     print(windows)     
#     # 2. Take every stride_len-th window
#     return windows[::stride_len]
# # Example
# arr = np.arange(15)
# result = gen_strides_np2(arr, stride_len=2, window_len=4)
# print(result)