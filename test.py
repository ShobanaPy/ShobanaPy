from tkinter import *
from tkinter import filedialog,Canvas

from PIL import Image,ImageTk,ImageFont,ImageDraw


window=Tk()
window.title("Adding watermark to image")
window.geometry("800x500")
window.config(bg="white")


canvas=Canvas()

def add_watermark():
    #global file_path
    #open the original image
    image=Image.open("bird-ellipse.png").convert("RGBA")

    #Make a blank (fully transparent white) image with same size
    text_layer= Image.new("RGBA",image.size,(255,255,255,0))

    #Choose font  and size
    try:
        font = ImageFont.truetype("arial.ttf", 36)
    except IOError:
        font = ImageFont.load_default()
        print("Arial font not found, using default font.")

    # watermark_test-properties
    watermark_text = "Shobana's work"

    draw=ImageDraw(text_layer)
    return draw

#wm=add_watermark()
button2=Button(window, text='Add Watermark',command=add_watermark)
button2.config(bg="cyan")

button2.pack()
canvas.pack(pady=20)
window.mainloop()