from PIL import Image

def load_pixels(path):
    """
    Load the pixels of an image and return them as a bytearray along with the image size"""
    img = Image.open(path)
    img = img.convert("RGB")
    ba = bytearray(img.tobytes())
    return ba, img.size

def message_to_bits(message):
    """
    Convert a string message to a list of bits (0s and 1s)"""
    bits = []
    for char in message:
        bits.extend([int(bit) for bit in format(ord(char), '08b')])
    return bits