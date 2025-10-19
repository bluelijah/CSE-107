import numpy as np

def myImageInverse(matrix):
    #use nested for loops to copy each pixel value and invert it
    inverted_matrix = np.zeros(matrix.shape) #empty matrix to hold inverted values
    rows, cols = matrix.shape 
    for i in range(rows):
        for j in range(cols):
            inverted_matrix[i, j] = 255 - matrix[i, j] #invert pixel value
        
    #using numpy vectorized operation instead of nested for loops
    #inverted_matrix = 255 - matrix

    return inverted_matrix