import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# --- USER CONFIGURATION: CORRECTED VALUES ---
IMAGE_PATH = 'map image.jpg'  # The name of your downloaded image

# Define the location and values of your image's color bar
# Use a pixel editor (like Paint or GIMP) to find the Y-pixel coordinates
COLORBAR_Y_START = 373  # Y-pixel for the bottom of the color scale (larger number)
COLORBAR_Y_END = 0      # Y-pixel for the top of the color scale (smaller number)

# Look at your legend to find the min and max values
VALUE_MIN = 0.0         # Value at the bottom of the color scale
VALUE_MAX = 300.0       # Value at the top of the color scale
UNIT = "µmol/m²"        # The unit of measurement from the legend
# --- END OF CONFIGURATION ---

# Load the image
try:
    img = Image.open(IMAGE_PATH)
    img_data = np.array(img)
except FileNotFoundError:
    print(f"Error: Image file not found at '{IMAGE_PATH}'")
    print("Please make sure the image is in the same folder as the script.")
    exit()

# Create a figure and axis to display the image
fig, ax = plt.subplots(figsize=(12, 8))
ax.imshow(img_data)
ax.set_title('Click on a location to extract the NO₂ value')
ax.axis('off')  # Hide the axes

# This function will be called every time you click on the image
def onclick(event):
    if event.inaxes:
        # Get the x, y coordinates of the click
        ix, iy = int(event.xdata), int(event.ydata)
        
        # Get the RGBa color of the pixel at the clicked location
        pixel_color = img_data[iy, ix, :3] 

        # --- Core Logic: Find this color on the color bar ---
        # We assume the color bar is a vertical gradient. We scan it to find the best match.
        colorbar_x_pixel = 20 # A sample X-coordinate that is inside your color bar
        
        min_dist = float('inf')
        best_y = -1

        # Scan the color bar from top to bottom
        # This range now works correctly: range(0, 170)
        for y in range(COLORBAR_Y_END, COLORBAR_Y_START):
            bar_color = img_data[y, colorbar_x_pixel, :3]
            dist = np.linalg.norm(pixel_color - bar_color) # Euclidean distance in RGB space
            if dist < min_dist:
                min_dist = dist
                best_y = y
        
        # --- Value Calculation using Linear Interpolation ---
        # This formula is correct and will now work with the right inputs
        position_fraction = (best_y - COLORBAR_Y_START) / (COLORBAR_Y_END - COLORBAR_Y_START)
        
        # Calculate the final value
        estimated_value = VALUE_MIN + position_fraction * (VALUE_MAX - VALUE_MIN)
        
        # --- Display the result on the image ---
        text = f'{estimated_value:.1f} {UNIT}'
        
        # Add a text annotation with a white background for readability
        ax.annotate(text, (ix, iy), xytext=(10, 10), textcoords='offset points',
                    ha='left', va='bottom',
                    bbox=dict(boxstyle='round,pad=0.5', fc='white', alpha=0.7),
                    arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0'))
        
        fig.canvas.draw()
        print(f"Clicked at ({ix}, {iy}). Estimated value: {text}")

# Connect the onclick function to the mouse click event
cid = fig.canvas.mpl_connect('button_press_event', onclick)

plt.show()