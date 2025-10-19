#python3 -m venv myvenv
#source myvenv/bin/activate
#pip install Pillow
#pip install numpy
#python3 task1.py ...

#--- IMAGE DISPLAY ---

from PIL import Image
import numpy as np
import MyImageFunctions

img = Image.open('tree.tif') #if image in same folder as task1.py orelse do relative path
img.show()

pixel_matrix = np.array(img) #matrix to pass to MyImageFunctions.py functions
#print(pixel_matrix) #print pixel matrix

#calling function from MyImageFunctions.py
inverted_matrix = MyImageFunctions.myImageInverse(pixel_matrix)
print('Inverted Matrix:')
print(inverted_matrix) #print out the inverted matrix

inverted_img = Image.fromarray(inverted_matrix.astype('uint8')) #convert back to image
inverted_img.show()
inverted_img.save('inverted_tree.tif') #save image if needed

#QUESTIONS:
#1. What is the maximum pixel value of your inverse image?
#Answer: 
inverted_max_pixel_value = np.max(inverted_matrix)
print("Inverted Max pixel value:", inverted_max_pixel_value)
#2. How is this maximum value related to the values of the original image? 
#Answer: The max values are related as they inversely represent the lowest values of eachother. The max of the inverse is the lowest of the original - 255 * (-1), and vice versa.
original_max_pixel_value = np.max(pixel_matrix)
print("Original Max pixel value:", original_max_pixel_value)
#3. What was the most difficult part of this task?
#Answer: none this task was straight forward given there were no specifications except for copying values from the original matrix to the inverted that made me hardcode instead of using libraries.
