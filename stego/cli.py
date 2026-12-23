import argparse
import sys
from stego.core import hide, reveal

def main():
        
    parser = argparse.ArgumentParser(description = "Steganography CLI Tool to hide and reveal" 
                                    " messages from images.")

    subparsers = parser.add_subparsers(dest='command', help="Available commands", required=True)

    hide_parser = subparsers.add_parser('hide', help="Hide a message in an image")
    hide_parser.add_argument('input_image', type=str, help="Path to the input image")
    hide_parser.add_argument('message', type=str, help="Message to hide in the image")
    hide_parser.add_argument('output_image', type=str, help="Path to save the output image")

    reveal_parser = subparsers.add_parser('reveal', help="Reveal a hidden message from an image")
    reveal_parser.add_argument('input_image', type=str, help="Path to the image with the hidden" 
                            " message")
    
    args = parser.parse_args()
    
    if args.command == 'hide':
        try:
            hide(args.input_image, args.message, args.output_image)
            print(f"Message hidden in '{args.output_image}'.")
        except (ValueError, OSError) as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.command == 'reveal':
        try:
            message = reveal(args.input_image)
            print(f"Hidden message: {message}")
        except (ValueError, OSError) as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)