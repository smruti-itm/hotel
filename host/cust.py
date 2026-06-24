from  tkinter import*
from tkinter   import ttk
from PIL  import Image ,ImageTk
class Login_Window:
    def __init__(self,root):
        self.root=root
        self.root.title("Login ")
        self.root.geometry("1550x800+0+0")
        self.bg=ImageTk.PhotoImage(file=r"C:\Users\SMRUTI\Desktop\host\hotel images\taj.jpg")
        lbl_bg=Label(self.root, image = self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)
        
        frame = Frame(self.root, bg='black')
        frame.place(x=610,y=170, width=360, height=450)
        img1 = Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images")
        img1=img1.resize((100,100),Image.ANTIALIAS)




if __name__ == "__main__":
    root = Tk()
    app=Login_Window(root)
    root.mainloop()
            
        
