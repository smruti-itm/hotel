import __main__
from tkinter import *
from PIL import Image , ImageTk
from customer import Cust_win
from room import Roombooking
from  details import DetailsRoom

class  HotelmanagementSystem:
    def __init__(self,root):
        self.root = root
        self.root.title("hotel management system")
        self.root.geometry("1550x800+0+0")
        
        
        img1 = Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images\hotel1.png")
        img1=img1.resize((1550,140),Image.LANCZOS)
        self.photoImg1 = ImageTk.PhotoImage(img1)
        
        lblimg =Label(self.root,image=self.photoImg1,bd=4,relief=RIDGE)
        lblimg.place(x=0 , y=0, width=1550, height = 140)
        
        
        
        
        img2 = Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images\logohotel.png")
        img2=img2.resize((230,140),Image.LANCZOS)
        self.photoImg2 = ImageTk.PhotoImage(img2)
        
        
        lblimg =Label(self.root,image=self.photoImg2,bd=4,relief=RIDGE)
        lblimg.place(x=0 , y=0, width=230, height = 140)
        
        
        
        
        lbl_title =Label(self.root,text="HOTEL MANAGEMENT SYSTEM" , font=("times new roman" ,40,'bold'),bg="black",fg="gold" ,bd=4, relief =RIDGE)
        lbl_title.place(x=0,y=140,width=1550, height=50)
        
        main_frame =Frame(self.root,bd=4, relief=RIDGE)
        main_frame.place(x=0, y=190 , width=1550 , height=620)
        
        
        
        
        lbl_menu =Label(main_frame,text="Menu" , font=("times new roman" ,20,'bold'),bg="black",fg="gold" ,bd=4, relief =RIDGE)
        lbl_menu.place(x=0,y=0,width=230)
        
        
        
        btn_frame =Frame(main_frame,bd=4, relief=RIDGE)
        btn_frame.place(x=0, y=35 , width=228 , height=190)
        
        
        
        
        cust_btn=Button(btn_frame , text = "CUSTOMER", command=self.cust_details,width=22, font=("times new roman" ,12,'bold'),bg="black",fg="gold" ,bd=4, cursor="hand1")
        cust_btn.grid(row=0, column=0,pady=1)
        
        
        
        room_btn=Button(btn_frame , text = "ROOM",command=self.roombooking,width=22, font=("times new roman" ,12,'bold'),bg="black",fg="gold" ,bd=4, cursor="hand1")
        room_btn.grid(row=1, column=0,pady=1)
        
        
        details_btn=Button(btn_frame , text = "DETAILS",command=self.details_room,width=22, font=("times new roman" ,12,'bold'),bg="black",fg="gold" ,bd=4, cursor="hand1")
        details_btn.grid(row=2, column=0,pady=1)
        
        
        report_btn=Button(btn_frame , text = "REPORT",width=22, font=("times new roman" ,12,'bold'),bg="black",fg="gold" ,bd=4, cursor="hand1")
        report_btn.grid(row=3, column=0,pady=1)
        
        logout_btn=Button(btn_frame , text = "LOGOUT",command=self.logout,width=22, font=("times new roman" ,12,'bold'),bg="black",fg="gold" ,bd=4, cursor="hand1")
        logout_btn.grid(row=4, column=0,pady=1)
        
        
        img3 = Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images\slide3.jpg")
        img3=img3.resize((1310,590),Image.LANCZOS)
        self.photoImg3 = ImageTk.PhotoImage(img3)
        
        
        lblimg =Label(main_frame,image=self.photoImg3,bd=4,relief=RIDGE)
        lblimg.place(x=225 , y=0, width=1310, height = 590)
        
        
        img4 = Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images\myh.jpg")
        img4=img4.resize((230,210),Image.LANCZOS)
        self.photoImg4 = ImageTk.PhotoImage(img4)
        
        
        lblimg =Label(main_frame,image=self.photoImg4,bd=4,relief=RIDGE)
        lblimg.place(x=0 , y=225, width=230, height = 210)
        
        
        
        img5 = Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images\khana.jpg")
        img5=img5.resize((230,190),Image.LANCZOS)
        self.photoImg5 = ImageTk.PhotoImage(img5)
        
        
        lblimg =Label(main_frame,image=self.photoImg5,bd=4,relief=RIDGE)
        lblimg.place(x=0 , y=420, width=230, height = 190)
        
        
    def cust_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Cust_win(self.new_window)
        
    def roombooking(self):
        
        self.new_window = Toplevel(self.root)
        self.app = Roombooking(self.new_window)
        
    def  details_room(self):
        
        self.new_window = Toplevel(self.root)
        self.app = DetailsRoom(self.new_window)
    def logout(self):
        self.root.destory()
            
            
        
            
    
            
        
      
        
        
        
        
        
        
        
        




if __name__  == "__main__":
    root = Tk()
    obj= HotelmanagementSystem(root)
    root.mainloop()        