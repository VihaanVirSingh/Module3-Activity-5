from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.title('image')
root.geometry('1080x720')

img = Image.open("img.jpg")

resized_image = img.resize((500, 500), Image.Resampling.LANCZOS)

image = ImageTk.PhotoImage(resized_image)

label = Label(root, image=image, height=720, width=720)
label.place(x=50, y=0)
label2 = Label(root, text="This is how you add image in Tkinter Window")
label2.place(x=40, y=360)

root.mainloop()
