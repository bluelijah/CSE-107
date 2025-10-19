import numpy as np

def myImageResize(inImage_pixels, outRows, outCols, method):
    """
    Resizes a grayscale image using nearest neighbor or bilinear interpolation.

    Calling syntax:
        resized_image = myImageResize(inImage_pixels, outRows, outCols, method)

    Input parameters:
        inImage_pixels: numpy matrix representing a grayscale image (float32)
        outRows: number of rows in the resized image (int)
        outCols: number of columns in the resized image (int)
        method: interpolation method - 'nearest' or 'bilinear' (string)

    Output:
        resized numpy matrix image (float32)

    History:
        Created for Lab 2, CSE 107
    """
    # Get dimensions of input image
    inRows, inCols = inImage_pixels.shape

    # Create output matrix for resized image
    outImage_pixels = np.zeros((outRows, outCols), dtype=np.float32)

    # Compute scaling factors
    row_scale = inRows / outRows
    col_scale = inCols / outCols

    # Loop through each pixel in output image
    for out_row in range(outRows):
        for out_col in range(outCols):
            # Find corresponding location in input image
            in_row = out_row * row_scale
            in_col = out_col * col_scale

            # Nearest neighbor interpolation
            if method == 'nearest':
            
                # Round to nearest integer pixel location
                nearest_row = int(round(in_row))
                nearest_col = int(round(in_col))

                # Clamp to valid range
                nearest_row = min(nearest_row, inRows - 1)
                nearest_col = min(nearest_col, inCols - 1)

                # Get pixel value
                outImage_pixels[out_row, out_col] = inImage_pixels[nearest_row, nearest_col]

            # Bilinear interpolation
            elif method == 'bilinear':

                # Get the four neighboring pixel locations
                row_floor = int(np.floor(in_row))
                row_ceil = int(np.ceil(in_row))
                col_floor = int(np.floor(in_col))
                col_ceil = int(np.ceil(in_col))

                # Clamp to valid range
                row_floor = min(row_floor, inRows - 1)
                row_ceil = min(row_ceil, inRows - 1)
                col_floor = min(col_floor, inCols - 1)
                col_ceil = min(col_ceil, inCols - 1)

                # Get the four pixel values
                pixel_00 = inImage_pixels[row_floor, col_floor]
                pixel_01 = inImage_pixels[row_floor, col_ceil]
                pixel_10 = inImage_pixels[row_ceil, col_floor]
                pixel_11 = inImage_pixels[row_ceil, col_ceil]

                # Call bilinear interpolation function
                outImage_pixels[out_row, out_col] = mybilinear(
                    row_floor, col_floor, row_ceil, col_ceil,
                    pixel_00, pixel_01, pixel_10, pixel_11,
                    in_row, in_col
                )

    return outImage_pixels


def mybilinear(row0, col0, row1, col1, pixel_00, pixel_01, pixel_10, pixel_11, target_row, target_col):
    """
    Performs bilinear interpolation to find pixel value at a target location.

    Calling syntax:
        interpolated_value = mybilinear(row0, col0, row1, col1,
                                        pixel_00, pixel_01, pixel_10, pixel_11,
                                        target_row, target_col)

    Input parameters:
        row0, col0: location of top-left pixel (int)
        row1, col1: location of bottom-right pixel (int)
        pixel_00: value at (row0, col0) (float)
        pixel_01: value at (row0, col1) (float)
        pixel_10: value at (row1, col0) (float)
        pixel_11: value at (row1, col1) (float)
        target_row: row location to interpolate (float)
        target_col: column location to interpolate (float)

    Output:
        interpolated pixel value (float)

    History:
        Created for Lab 2, CSE 107
    """
    # Handle edge case where all four pixels are the same location
    if row0 == row1 and col0 == col1:
        return pixel_00

    # Handle edge case where pixels are in same row
    if row0 == row1:
        # Linear interpolation along column only
        if col1 == col0:
            return pixel_00
        t = (target_col - col0) / (col1 - col0)
        return pixel_00 * (1 - t) + pixel_01 * t

    # Handle edge case where pixels are in same column
    if col0 == col1:
        # Linear interpolation along row only
        if row1 == row0:
            return pixel_00
        t = (target_row - row0) / (row1 - row0)
        return pixel_00 * (1 - t) + pixel_10 * t

    # Full bilinear interpolation
    # Compute normalized position within the cell (0 to 1)
    s = (target_row - row0) / (row1 - row0)  # Vertical position
    t = (target_col - col0) / (col1 - col0)  # Horizontal position

    # Bilinear interpolation formula
    # Interpolate along columns first, then along row
    top = pixel_00 * (1 - t) + pixel_01 * t
    bottom = pixel_10 * (1 - t) + pixel_11 * t
    result = top * (1 - s) + bottom * s

    return result


def myRMSE(image1_pixels, image2_pixels):
    """
    Computes the Root Mean Squared Error (RMSE) between two images.

    Calling syntax:
        rmse_value = myRMSE(image1_pixels, image2_pixels)

    Input parameters:
        image1_pixels: first numpy matrix representing a grayscale image (float32)
        image2_pixels: second numpy matrix representing a grayscale image (float32)

    Output:
        RMSE value between the two images (float)

    History:
        Created for Lab 2, CSE 107
    """
    # Get dimensions
    M, N = image1_pixels.shape

    # Compute squared differences
    squared_diff = (image1_pixels - image2_pixels) ** 2

    # Compute mean of squared differences
    mean_squared_diff = np.sum(squared_diff) / (M * N)

    # Compute square root
    rmse = np.sqrt(mean_squared_diff)

    return rmse