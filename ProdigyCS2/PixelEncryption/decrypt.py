from PIL import Image
import numpy as np

def decrypt_image(input_path, output_path, key):
    # Open encrypted image
    image = Image.open(input_path)

    # Convert image into NumPy array
    pixels = np.array(image)

    # Decrypt using XOR
    decrypted_pixels = pixels ^ key

    # Convert array back to image
    decrypted_image = Image.fromarray(decrypted_pixels)

    # Save decrypted image
    decrypted_image.save(output_path)

    print("Image Decrypted Successfully!")