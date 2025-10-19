#python3 -m venv myvenv
#source myvenv/bin/activate
#pip install Pillow
#pip install numpy
#python3 task1.py ...

#--- IMAGE DISPLAY ---

from PIL import Image
import numpy as np

img = Image.open('Beginnings.jpg') #if image in same folder as task1.py orelse do relative path
img.show()

#--- GRAYSCALE CONVERSION ---

#convert to grayscale without pillow
#converts an image represented as a 2D list of RGB tuples to grayscale
#arguments - image_data: A list of lists, where each inner list represents a row of pixels, and each pixel is an RGB tuple
#returns: A new list of lists representing the grayscale image, each pixel having a single intensity value from 0 to 255
def convert_to_grayscale(image_data):
    grayscale_image = []
    for row in image_data:
        grayscale_row = []
        for pixel in row:   
            r, g, b = pixel
            #standard weighted average formula for luminance
            gray_value = int(0.299 * r + 0.587 * g + 0.114 * b)
            grayscale_row.append(gray_value)
        grayscale_image.append(grayscale_row)
    return grayscale_image

#example usage (assuming 'my_image_data' is a 2D list of RGB tuples):
#ex. a 2x2 red image:
#my_image_data = [
#   [(255, 0, 0), (255, 0, 0)],
#   [(255, 0, 0), (255, 0, 0)]
#]
#grayscale_result = convert_to_grayscale(my_image_data)
#print(grayscale_result)

#convert to grayscale using pillow
grayscale_image = img.convert('L')
grayscale_image.show()

#--- PIXEL VALUES IN MATRIX ---

#print('PIXEL MATRIX converting image to numpy array to get pixel values in matrix form without pillow')
def load_ppm(filename):
    with open(filename, "r") as f:
        magic_number = f.readline().strip()
        assert magic_number == "P3", "Only P3 (ASCII) PPM supported"

        #skip comments of file if comments exist
        line = f.readline().strip()
        while line.startswith("#"):
            line = f.readline().strip()

        width, height = map(int, line.split())

        #ignore max value
        max_val = int(f.readline().strip())

        #read pixels of each line
        pixels = []
        for line in f:
            pixels.extend(map(int, line.split()))

        #put into np array
        img_array = np.array(pixels, dtype=np.uint8).reshape((height, width, 3))
        return img_array

#convert Beginnings.jpg Beginnings.ppm or whatever your image is to ppm format
#pixel_matrix = load_ppm("Beginnings.ppm")
#print(pixel_matrix.shape)
#print(pixel_matrix)


print('PIXEL MATRIX converting image to numpy array to get pixel values in matrix form using pillow')
pixel_matrix = np.array(img)
print(pixel_matrix.shape)
print(pixel_matrix)

#--- FINDING MAX PIXEL VALUE ---

print('MAX PIXEL VALUE using for loops instead of numpy')
def find_max_pixel_value(pixel_matrix):
    max_value = 0
    for row in pixel_matrix:
        for pixel in row:
            for value in pixel:
                if value > max_value:
                    max_value = value
    return max_value
max_pixel_value = find_max_pixel_value(pixel_matrix)
print("Max pixel value:", max_pixel_value)

#print('MAX PIXEL VALUE pure numpy way')
#max_pixel_value = np.max(pixel_matrix)
#print("Max pixel value:", max_pixel_value)

#--- CREATE NEW MATRIX ROTATED 90 DEGREES , CREATING IMAGE FROM IT, SHOWING IMAGE, AND SAVING IMAGE---
print('90 DEGREE ROTATION: creating new numpy matrix and using nested for loops to copy pixel values')
def rotate_image_90_degrees(pixel_matrix, direction="clockwise"):
    if pixel_matrix.ndim == 2: #for grayscale
        height, width = pixel_matrix.shape
        rotated_matrix = np.zeros((width, height), dtype=pixel_matrix.dtype)
        for i in range(height):
            for j in range(width):
                if direction =="clockwise":
                    rotated_matrix[j, height - 1 - i] = pixel_matrix[i, j]
                else:  # counterclockwise
                    rotated_matrix[width - 1 - j, i] = pixel_matrix[i, j]
    else:  #for color
        height, width, channels = pixel_matrix.shape
        rotated_matrix = np.zeros((width, height, channels), dtype=pixel_matrix.dtype)
        for i in range(height):
            for j in range(width):
                if direction == "clockwise":
                    rotated_matrix[j, height - 1 - i] = pixel_matrix[i, j]
                else:  # counterclockwise
                    rotated_matrix[width - 1 - j, i] = pixel_matrix[i, j]
    return rotated_matrix

#use grayscale matrix instead of color one
grayscale_matrix = np.array(grayscale_image)
#clockwise rotation
rotated_cw = rotate_image_90_degrees(grayscale_matrix, "clockwise")
rotated_cw_img = Image.fromarray(rotated_cw)
rotated_cw_img.show()
rotated_cw_img.save("rotated_clockwise_grayscale_image.jpg")

#counterclockwise rotation
rotated_ccw = rotate_image_90_degrees(grayscale_matrix, "counterclockwise")
rotated_ccw_img = Image.fromarray(rotated_ccw)
rotated_ccw_img.show()
rotated_ccw_img.save("rotated_counterclockwise_grayscale_image.jpg")

#print('90 DEGREE ROTATION using numpy built in function')
#rotated_matrix = np.rot90(pixel_matrix)
#rotated_image = Image.fromarray(rotated_matrix)
#rotated_image.show()
#rotated_image.save("rotated_image.jpg")

#--- MAX PIXEL VALUE IN ROTATED IMAGE ---

print('MAX PIXEL IN ROTATED IMAGE using for loops instead of numpy')
def find_rotated_max_pixel_value(rotated_matrix):
    max_value = 0
    for row in rotated_matrix:
        for pixel in row:
            if isinstance(pixel, np.ndarray) or isinstance(pixel, (list, tuple)):
                for value in pixel:
                    if value > max_value:
                        max_value = value
            else: 
                if pixel > max_value:
                    max_value = pixel
    return max_value
rotated_max_pixel_value = find_rotated_max_pixel_value(rotated_matrix)
print("Max pixel value:", rotated_max_pixel_value)

#print('MAX PIXEL IN ROTATED IMAGE using numpy built in function')
#rotated_max_pixel_value = np.max(rotated_matrix)
#print("Max pixel value:", rotated_max_pixel_value)

#--- QUESTIONS FOR TASK 1 ---

#1. What is the maximum pixel value of your grayscale Beginnings image?
print("Max pixel value of grayscale image:", np.max(np.array(grayscale_image)))
#ANSWER: 211
#2. What is the maximum pixel value of your clockwise rotated grayscale image?
print("Max pixel value of rotated grayscale image:", np.max(np.array(grayscale_image.rotate(-90))))
#ANSWER: 211
#3. Should these be the same? Why or why not? 
#ANSWER: Of course, becuase rotating an image does not change its pixel values, it only changes their positions.
#4. What was the most difficult part of this task?
#ANSWER: Converting the image to a pixel matrix without using numpy or pillow was a bit tricky, especially handling the PPM format correctly.
