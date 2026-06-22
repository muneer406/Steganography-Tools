import os
import ffmpeg
from PIL import Image
import math

def get_binary_data(file_path):
    with open(file_path, 'rb') as f:
        return ''.join(format(byte, '08b') for byte in f.read())

def create_image(binary_data, width, height, img_num, output_dir):
    img = Image.new('RGB', (width, height))
    pixels = img.load()

    total_pixels = width * height
    data_len = len(binary_data)
    
    for i in range(total_pixels):
        if i * 3 >= data_len:
            pixels[i % width, i // width] = (0, 255, 0)  # Fill extra space with green
        else:
            bit_triplet = binary_data[i * 3:(i * 3) + 3].ljust(3, '0')
            pixels[i % width, i // width] = tuple(int(bit) * 255 for bit in bit_triplet)
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    img.save(os.path.join(output_dir, f'image_{img_num}.png'))

def store_data_in_images(file_path, width, height):
    binary_data = get_binary_data(file_path)
    total_pixels = width * height
    data_len = len(binary_data)
    bits_per_image = total_pixels * 3  # Each pixel stores 3 bits
    
    total_images = math.ceil(data_len / bits_per_image)
    output_dir = "output_images"

    for img_num in range(total_images):
        start = img_num * bits_per_image
        end = min(start + bits_per_image, data_len)
        create_image(binary_data[start:end], width, height, img_num, output_dir)
    
    print(f"Data stored in {total_images} image(s) in '{output_dir}' directory.")
    return total_images, output_dir

def create_lossless_video(image_dir, output_video):
    ffmpeg.input(os.path.join(image_dir, 'image_%d.png'), framerate=1).output(output_video, vcodec='ffv1').run()
    print(f"Lossless video created: {output_video}")

def extract_frames_from_video(video_path, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    ffmpeg.input(video_path).output(os.path.join(output_dir, 'frame_%d.png')).run()
    print(f"Frames extracted to '{output_dir}'")

def extract_binary_from_image(image_path):
    img = Image.open(image_path)
    width, height = img.size
    pixels = img.load()
    binary_data = ""

    for i in range(width * height):
        r, g, b = pixels[i % width, i // width]
        binary_data += f'{r//255}{g//255}{b//255}'

    return binary_data

def decode_images_to_binary(image_paths):
    full_binary_data = ""
    
    for image_path in image_paths:
        full_binary_data += extract_binary_from_image(image_path)
    
    return full_binary_data

def binary_to_file(binary_data, output_file):
    byte_data = bytearray()
    for i in range(0, len(binary_data), 8):
        byte_data.append(int(binary_data[i:i+8], 2))
    
    with open(output_file, 'wb') as f:
        f.write(byte_data)
    
    print(f"Data successfully decoded to {output_file}.")

def main():
    print("Welcome to the Data Hider & Extractor!")
    print("You can hide data in images, create a lossless video, or extract data from a video.")
    print("Options:\n1. Hide Data and Create Video\n2. Extract Data from Video\n")
    
    choice = input("Enter your choice (1/2): ")

    if choice == '1':
        file_path = input("Enter the file path to hide: ")
        width = int(input("Enter image width: "))
        height = int(input("Enter image height: "))
        video_output = input("Enter output video filename (e.g., output.mkv): ")
        
        if os.path.exists(file_path):
            total_images, image_dir = store_data_in_images(file_path, width, height)
            create_lossless_video(image_dir, video_output)
            # Clean up images
            for img_file in os.listdir(image_dir):
                os.remove(os.path.join(image_dir, img_file))
            os.rmdir(image_dir)
            print("Images deleted after video creation.")
        else:
            print("File not found!")

    elif choice == '2':
        video_path = input("Enter the path of the video to extract data from: ")
        output_dir = "extracted_frames"
        extract_frames_from_video(video_path, output_dir)
        
        image_paths = [os.path.join(output_dir, f) for f in sorted(os.listdir(output_dir)) if f.endswith(".png")]
        binary_data = decode_images_to_binary(image_paths)
        
        output_file = input("Enter output file name: ")
        binary_to_file(binary_data, output_file)
        
        # Clean up extracted frames
        for frame in os.listdir(output_dir):
            os.remove(os.path.join(output_dir, frame))
        os.rmdir(output_dir)
        print("Extracted frames deleted after decoding.")
    
    else:
        print("Invalid choice! Exiting...")

if __name__ == "__main__":
    main()
