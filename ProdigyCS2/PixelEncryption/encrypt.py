from PIL import Image
import numpy as np

def encrypt_image(input_path, output_path, key):
    # Open image
    image = Image.open(input_path)

    # Convert image into NumPy array
    pixels = np.array(image)

    # Encrypt pixels using XOR
    encrypted_pixels = pixels ^ key

    # Convert array back to image
    encrypted_image = Image.fromarray(encrypted_pixels)

    # Save encrypted image
    encrypted_image.save(output_path)

    print("Image Encrypted Successfully!")