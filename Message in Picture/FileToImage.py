import cv2
import numpy as np

def binToImg(bin_data, width=256, height=256):
    # Binary data to convert
    binary_data = ''.join(format(ord(char), '08b') for char in bin_data)

    # Calculate the image dimensions needed to fit the binary data
    num_elements = len(binary_data)
    
    # Calculate the number of rows based on user-provided width and height
    num_cols = width
    num_rows = height

    # Calculate the total number of images needed
    total_images = int(np.ceil(num_elements / (num_rows * num_cols)))

    # Process each chunk of data and create images
    for i in range(total_images):
        # Calculate the starting and ending indices for the current chunk
        start_index = i * num_rows * num_cols
        end_index = (i + 1) * num_rows * num_cols

        # Extract the current chunk of data
        current_data = binary_data[start_index:end_index]

        # Reshape the current chunk to match the image dimensions
        current_array = np.array([int(x) for x in current_data])
        current_array.resize((num_rows, num_cols))

        # Scale the array to 255 (white) and 0 (black)
        image_array = current_array * 255

        # Convert the array to an image
        image = np.array(image_array, dtype=np.uint8)

        # Save the image in PNG format with a unique filename
        filename = f"binary_image_{i + 1}.png"
        cv2.imwrite(filename, image, [cv2.IMWRITE_PNG_COMPRESSION, 0])

    print("Done!")

# Get user input for width and height
user_width = int(input("Enter the desired width (default is 256): ") or 256)
user_height = int(input("Enter the desired height (default is 256): ") or 256)

# Test your function with user input
with open("text.txt", "r") as f:
    test_data = f.read()
binToImg(test_data, width=user_width, height=user_height)

# test_data1 = "Hello, world!"
# binToImg(test_data1, width=user_width, height=user_height)

