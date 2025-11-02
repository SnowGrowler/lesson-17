from tkinter import*
from PIL import Image, ImageTk

root = Tk()
root.title('image')
root.geometry('400x400')

upload = Image.open("il_fullxfull.5319551684_msbm.avif")

image = ImageTk.PhotoImage(upload)

label = Label(root, image=image, height=500, width=500)
label.place(x=50, y=360)
label2 = Label(root, text="This is how you add an image in Tkinter Window")
label2.place(x = 40, y=360)

root.mainloop()