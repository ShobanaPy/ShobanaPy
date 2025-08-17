from tkinter import *
from tkinter import filedialog,Canvas

from PIL import Image,ImageTk,ImageFont,ImageDraw


window=Tk()
window.title("Adding watermark to image")
window.geometry("800x500")
window.config(bg="white")


canvas = Canvas(window, width=500, height=350, bg="lightgray")
file_path=""
current_image=None

def click():
    global file_path
    global current_image
        # Open the file dialog and get the path
    file_path = filedialog.askopenfilename(
        title="Select an Image File",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp"),
                   ("All Files", "*.*")]
    )
    if file_path:

        pil_image = Image.open(file_path)

        # Get canvas dimensions
        canvas_width = canvas.winfo_width()
        canvas_height = canvas.winfo_height()

        # Get image dimensions
        img_width, img_height = pil_image.size

        # Calculate scaling ratio
        ratio = min(canvas_width / img_width, canvas_height / img_height)
        new_width = int(img_width * ratio)
        new_height = int(img_height * ratio)

        # Resize while maintaining aspect ratio
        resized_image = pil_image.resize((new_width, new_height), Image.LANCZOS)

        tk_image = ImageTk.PhotoImage(resized_image)
        canvas.delete("all")
        canvas.create_image(canvas_width // 2, canvas_height // 2, image=tk_image)
        canvas.image = tk_image


def add_watermark(file_path,watermark_text):
    global current_image
    #open the original image
    image=Image.open(file_path).convert("RGBA")

    #Make a blank (fully transparent white) image with same size
    text_layer=Image.new("RGBA",image.size,(255,255,255,0))
    #canvas.image=blank

    #Choose font  and size
    try:
        font = ImageFont.truetype("arial.ttf", 200)
    except IOError:
        font = ImageFont.load_default()
        print("Arial font not found, using default font.")

    # watermark_text-properties

    draw=ImageDraw.Draw(text_layer)
    # Get image width/height
    width, height = image.size

    # Position the watermark at bottom right
    bbox = draw.textbbox((0,0),watermark_text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = (width - text_width) / 2
    y = (height - text_height) / 2

    # Draw the watermark text
    draw.text((x, y), watermark_text, font=font, fill=(255, 255, 255, 255))
    # Combine the original image with the text layer
    watermarked = Image.alpha_composite(image, text_layer)
    current_image=watermarked
    # Resize to fit canvas
    canvas_width = canvas.winfo_width()
    canvas_height = canvas.winfo_height()
    img_width, img_height = watermarked.size
    ratio = min(canvas_width / img_width, canvas_height / img_height)
    new_width = int(img_width * ratio)
    new_height = int(img_height * ratio)
    resized_image = watermarked.resize((new_width, new_height), Image.LANCZOS)

    # Convert for Tkinter display
    tk_image = ImageTk.PhotoImage(resized_image)
    canvas.delete("all")
    canvas.create_image(canvas_width // 2, canvas_height // 2, image=tk_image)
    canvas.image = tk_image


    #Save as PNG (to keep transparency) or JPEG

    #watermarked.convert("RGB").save(output_image_path, "JPEG")
def save_image():
    file_path = filedialog.asksaveasfilename(defaultextension=".png",
                                             filetypes=[("PNG files", "*.png"),("JPEG files", "*.jpg")])
    if file_path:
       current_image.save(file_path)



button1=Button(window, text='Click Here',command=click)
button1.config(bg="yellow")
#button1.config(command=click)

button2=Button(window, text='Add Watermark',command=lambda: add_watermark(file_path,"My new work"))
button2.config(bg="cyan")

button3=Button(window, text='Save Image',command=save_image)
button3.config(padx=5)

button1.pack()
canvas.pack(pady=20)
button2.pack(pady=(0,10))
button3.pack()
window.mainloop()