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

def bits_to_bytes(bits):
    """
    Convert a list of bits back to bytes"""
    byte_array = bytearray()
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        byte_array.append(int(''.join(str(bit) for bit in byte), 2))
    bytes_message = bytes(byte_array)
    return bytes_message

def extract(pixels):
    """
    Extract the payload from the pixel data"""
    lsb_pixels = [pixel & 1 for pixel in pixels]
    header_bits = lsb_pixels[:32]
    byte_length = int(''.join(str(bit) for bit in header_bits), 2)
    if 32 + byte_length * 8 > len(lsb_pixels):
        raise ValueError("The extracted message length exceeds the available pixel data. "
                         "The image may not contain a valid hidden message.")
    message_bits = lsb_pixels[32:32 + byte_length * 8]
    message_bytes = bits_to_bytes(message_bits)
    try:
        message = message_bytes.decode('utf-8')
    except UnicodeDecodeError:
        raise ValueError("The extracted message could not be decoded. It may be corrupted or not " 
                         "a valid UTF-8 string.") from None   
    return message

def hide(input_path, message, output_path):
    """
    Hide a message in an image and save the modified image"""
    pixels, size = load_pixels(input_path)
    capacity = (len(pixels) - 32) // 8
    message_size = len(message.encode('utf-8'))
    if message_size > capacity:
        raise ValueError(f"Image holds {capacity} bytes, but your message is {message_size} bytes.")
    payload = build_payload(message)
    modified_pixels = embed(pixels, payload)
    save_pixels(modified_pixels, size, output_path)
    
def reveal(path):
    """
    Reveal a hidden message in an image"""
    pixels, _ = load_pixels(path)
    return extract(pixels)
    

 