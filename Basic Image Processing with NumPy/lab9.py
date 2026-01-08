import numpy as np
import math
from PIL import Image

def convert_to_grayscale(image: Image.Image) -> Image.Image:
    # Parameter:
    # image: This parameter is expected to be a color image object (from the Pillow library).
    #        It represents the image that you want to convert to grayscale.

    """Convert a color image to grayscale using Pillow."""
    return image.convert('L')  # Convert to grayscale mode 'L'

def adjust_brightness(pixel_array: np.ndarray, brightness_factor: float) -> np.ndarray:
    # Parameters:
    # pixel_array: This is a 2D NumPy array that contains pixel values of the image.
    #              Each value represents the intensity of a pixel in the range of 0 to 255.
    # brightness_factor: This is a scalar value (float) that determines how much to
    #                    adjust the brightness. A value greater than 1 increases
    #                    brightness, while a value less than 1 decreases it.
    # Note: You ARE NOT ALLOWED to use any loops for this task!

    """TODO: Adjust the brightness of a 2D NumPy array of pixel values."""
    # Your code here
    pixel_array_float=pixel_array.astype(np.float32)
    updated_pixel_array_float=np.clip((pixel_array_float*brightness_factor),0,255)
    return updated_pixel_array_float.astype(np.uint8)

def otsu_thresholding(pixel_array: np.ndarray) -> tuple[np.ndarray, float]:
    # Parameter:
    # pixel_array: This is a 2D NumPy array of pixel values representing
    #              a grayscale image. The function uses this array to compute
    #              an optimal threshold for converting the image into a binary format.

    """TODO: Perform Otsu's thresholding on a 2D NumPy array of pixel values."""
    # Your code here
    threshold=np.mean(pixel_array)
    pixel_array_float=pixel_array.astype(np.float32)
    count=0
    while True:
        pixel1=pixel_array_float[pixel_array_float>threshold]
        pixel2=pixel_array_float[pixel_array_float<=threshold]
        #partitioning
        new_threshold=(np.mean(pixel1)+np.mean(pixel2))/2
        if math.isclose(threshold,new_threshold):
            pixel_array_float[pixel_array_float>threshold]=255# the foreground
            pixel_array_float[pixel_array_float<=threshold]=0#the background
            # convert it into binary image
            pixel_array_=pixel_array_float.astype(np.uint8)
            return pixel_array_,new_threshold
        threshold=new_threshold
        count+=1
        if count>1000:
            print("Not converge!")
            pixel_array_float[pixel_array_float>threshold]=255# the foreground
            pixel_array_float[pixel_array_float<=threshold]=0#the background
            # convert it into binary image
            pixel_array_=pixel_array_float.astype(np.uint8)
            return pixel_array_,new_threshold
        
def median_filter(pixel_array: np.ndarray, kernel_size: int = 3) -> np.ndarray:
    # Parameters:
    # pixel_array: This is a 2D NumPy array of pixel values representing the image
    #              to which the median filter will be applied.
    # kernel_size: This is an optional parameter (default value is 3) that specifies
    #              the size of the square kernel used for the median filtering.
    #              The kernel size determines the area around each pixel that will be
    #              considered when calculating the median value. It should be an odd
    #              integer (e.g., 3, 5, 7) to ensure a center pixel.
    # Note: You can assume the kernel_size is always an odd number.
    
    """TODO: Apply median filtering to a NumPy array of pixel values using a specified kernel size."""
    padded=np.pad(pixel_array,pad_width=kernel_size//2,mode='edge')
    arr=np.zeros_like(pixel_array).astype(np.float32)
    x,y=pixel_array.shape
    for i in range(x):
        for j in range(y):
            arr_in=padded[i:i+kernel_size,j:j+kernel_size]
            median=np.median(arr_in)
            arr[i,j]=median
    image_arr=arr.astype(np.uint8)
    return image_arr