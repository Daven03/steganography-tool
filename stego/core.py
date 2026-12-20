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
    for byte in message.encode('utf-8'):
        bits.extend([int(bit) for bit in format(byte, '08b')])
    return bits

def build_payload(message):
    """
    Build a payload from the message"""
    byte_length = len(message.encode('utf-8'))
    header_bits = [int(bit) for bit in format(byte_length, '032b')]
    message_bits = message_to_bits(message)
    payload = header_bits + message_bits
    return payload

def embed(pixels, payload):
    """
    Embed the payload into the pixel data"""
    for index, bit in enumerate(payload):
        pixels[index] = pixels[index] & 0b11111110
        pixels[index] = pixels[index] | bit
    return pixels

def save_pixels(pixels, size, path):
    """
    Save the modified pixel data back to an image file"""
    if not path.lower().endswith('.png'):
        raise ValueError("Output path must have a .png extension to preserve data integrity.")
    img = Image.frombytes('RGB', size, pixels)
    img.save(path, format='PNG') 
    