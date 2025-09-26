import board
import time

import neopixel

# Create NeoPixel object
pixels = neopixel.NeoPixel(board.NEOPIX, 1, brightness=0.3)

# Define colors (R, G, B)
colors = [
(255, 0, 0),    # Red
(0, 255, 0),    # Green
(0, 0, 255),    # Blue
(255, 255, 0),  # Yellow
(255, 0, 255),  # Magenta
(0, 255, 255),  # Cyan
(255, 128, 0),  # Orange
(128, 0, 255),  # Purple
(255, 255, 255) # White
]

print("Starting NeoPixel color cycling on PROVES Kit")
color_index = 0

while True:
    color = colors[color_index]
    color_names = ["Red", "Green", "Blue", "Yellow", "Magenta", "Cyan", "Orange", "Purple", "White"]

    print(f"Color: {color_names[color_index]}")
    pixels[0] = color
    time.sleep(1)  # 1 second per color

    color_index = (color_index + 1) % len(colors)