# Before start project install pillow library which is used in image processing
# Photo slide Show Album

import tkinter as tk
import time
from PIL import Image, ImageTk

# Main window
root = tk.Tk()
root.title("My Photo Slide Show Album")
root.geometry("800x800")

# List of Image paths
image_paths = [
    r"D:\My Pictures\Manish2.jpeg",
    r"D:\My Pictures\Manish4.jpeg",
    r"D:\My Pictures\Manish5.jpeg",
    r"D:\My Pictures\Manish6.jpeg",
    r"D:\My Pictures\Manish3.jpeg",
    r"D:\My Pictures\Manish1.jpeg",
]

image_size = (600,600)
images = []
for path in image_paths:
    img = Image.open(path)
    img = img.resize(image_size)
    images.append(img) # adding each image in the list

# convert PIG images into tkinter friendly image
final_images = []
for eachimage in images:
    photo = ImageTk.PhotoImage(eachimage)
    final_images.append(photo)


# label whidget to keep photo
image_label = tk.Label(root)
image_label.pack(pady=30)

# SlideShow function
def start_slideshow():
    for photo in final_images:
        image_label.config(image = photo)
        image_label.image = photo
        root.update()
        time.sleep(1)

# Button
play_button = tk.Button(
    root,
    text="Play Button",
    font=("Arial",17),
    command=start_slideshow
)

play_button.pack(pady=30)

# Starts and keeps the window open
root.mainloop()