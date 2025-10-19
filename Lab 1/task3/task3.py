#python3 -m venv myvenv
#source myvenv/bin/activate
#pip install Pillow
#pip install numpy
#python3 task1.py ...

#creating a greyscale image of size 100rows x 256cols where the pixel value of each column increases from 0 to 255
from PIL import Image
import numpy as np

def create_greyscale_image(rows, cols):
    array = np.tile(np.arange(cols, dtype=np.uint8), (rows, 1))
    image = Image.fromarray(array, mode='L')
    
    return image

rows = 100
cols = 256

greyscale_image = create_greyscale_image(rows, cols)
greyscale_image.save('greyscale_image.tif')
greyscale_image.save('greyscale_image.png')
greyscale_image.show()

#compute average pixel value of the image using for loops
def compute_average_pixel_value(image):
    width, height = image.size
    total_value = 0
    num_pixels = width * height
    
    for y in range(height):
        for x in range(width):
            total_value += image.getpixel((x, y))
    
    average_value = total_value / num_pixels
    return average_value

average_pixel_value = compute_average_pixel_value(greyscale_image)
print(f'Average pixel value: {average_pixel_value}')

#average pixel value the easy way using numpy
#def compute_average_pixel_value_numpy(image):
    #array = np.array(image)
    #average_value = np.mean(array)
    #return average_value

#average_pixel_value_numpy = compute_average_pixel_value_numpy(greyscale_image)
#print(f'Average pixel value (using numpy): {average_pixel_value_numpy}')

#QUESTIONS:
#1. What is the average pixel value in your gradient image? 
#Answer: 127.5
#2. Why did you expect to get this value from the gradient image?
#Answer: Because the pixel values range from 0 to 255, and the average of these values is (0+255)/2 = 127.5
#3. What was the most difficult part of this task?
#Answer: again not using the built in functions, and instead using for loops to calculate the average pixel value