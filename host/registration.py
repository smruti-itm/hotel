from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector



class Register:
    
    def __init__(self,root):
        self.root=root
        self.root.title("Register")
        self.root.geometry("1600x900+0+0")
        
        #************** variables*************
        
        self.var_fname=StringVar()
        self.var_lname=StringVar()
        self.var_contact=StringVar()
        self.var_email=StringVar()
        self.var_sequirityQ=StringVar()
        self.var_sequirityA=StringVar()            
        self.var_pass = StringVar()
        self.var_confpass=StringVar()
        
        
        
        
        
        self.bg=ImageTk.PhotoImage(file=r"C:\Users\SMRUTI\Desktop\host\hotel images\0-3450_3d-nature-wallpaper-hd-1080p-free-download-new.jpg")
        bg_lbl=Label(self.root,image=self.bg)
        bg_lbl.place(x=0,y=0,relwidth=1,relheight=1)
        
        
        
        self.bg1=ImageTk.PhotoImage(file=r"C:\Users\SMRUTI\Desktop\host\hotel images\thought-good-morning-messages-LoveSove.jpg")
        bg_lbl=Label(self.root,image=self.bg1)
        bg_lbl.place(x=50,y=100,width=470,height=550)
        
        
        
        
        frame = Frame(self.root,bg="white")
        frame.place(x=520,y=100,width=800,height=550)
        
        
        
        register_lbl = Label(frame,text="REGISTER HERE",font=("times new roman",20,"bold"),fg="darkgreen",bg="white")
        register_lbl.place(x=20,y=20)
        
        
        fname = Label(frame,text="First Name",font=("times new roman",15,"bold"),bg="white")
        fname.place(x=50,y=100) 
        
        
        
        
        fname_entry=ttk.Entry(frame,textvariable=self.var_fname,font=("times new roman",15,"bold"))
        fname_entry.place(x=50,y=130,width=250)
        
        
        
        
        lname = Label(frame,text="Last Name",font=("times new roman",15,"bold"),bg="white")
        lname.place(x=370,y=100) 
        
        
        
        
        self.txt_lname=ttk.Entry(frame,textvariable=self.var_lname,font=("times new roman",15,"bold"))
        self.txt_lname.place(x=370,y=130,width=250)
        
        
        contact = Label(frame,text="Contact No",font=("times new roman",15,"bold"),bg="white")
        contact.place(x=50,y=170) 
        
        
        
        
        self.txt_contact=ttk.Entry(frame,textvariable=self.var_contact,font=("times new roman",15,"bold"))
        self.txt_contact.place(x=50,y=200,width=250)
        
        
        
        
        email = Label(frame,text="Email",font=("times new roman",15,"bold"),bg="white")
        email.place(x=370,y=170) 
        
        
        
        
        self.txt_email=ttk.Entry(frame, textvariable=self.var_email,font=("times new roman",15,"bold"))
        self.txt_email.place(x=370,y=200,width=250)
        
        
        
        #####
        security_Q = Label(frame,textvariable=self.var_sequirityQ, text="select sequirity question",font=("times new roman",15,"bold"),bg="white")
        security_Q.place(x=50,y=240)
        self.combo_securiy_Q= ttk.Combobox(frame,font=("times new roman",15,"bold"),state="readonly")
        self.combo_securiy_Q["values"] =("select","your birth place","your friend name","your pet name")
        self.combo_securiy_Q.place(x=50,y=270,width=250)
        self.combo_securiy_Q.current(0)
        
        
        
        security_A= Label(frame,text="sequrity answer",font=("times new roman",15,"bold"),bg="white")
        security_A.place(x=370,y=240)
        
        
        self.txt_secuirty=ttk.Entry(frame,textvariable=self.var_sequirityA,font=("times new roman",15,"bold"))
        self.txt_secuirty.place(x=370,y=270,width=250)
        
        
        
        
        pswd= Label(frame,text="password",font=("times new roman",15,"bold"),bg="white")
        pswd.place(x=50,y=310)
        self.txt_pswd=ttk.Entry(frame,textvariable=self.var_pass,font=("times new roman",15,"bold"))
        self.txt_pswd.place(x=50,y=340,width=250)
        
        
        
        
        confirm_pswd= Label(frame,text=" confirm password",font=("times new roman",15,"bold"),bg="white")
        confirm_pswd.place(x=370,y=310)
        
        self.txt_confirm=ttk.Entry(frame,textvariable=self.var_confpass,font=("times new roman",15,"bold"))
        self.txt_confirm.place(x=370,y=340,width=250)
        
        self.var_check = IntVar()
        checkbtn = Checkbutton(frame, variable=self.var_check,text=" I  agree  The Terms and Condition",font=("times new roman",12,"bold"),onvalue=1,offvalue=0)
        checkbtn.place(x=50, y=385)
        
        
        
        
        img= Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images\register-now-button1.jpg")
        img=img.resize((200,50),Image.LANCZOS)
        self.photoimage = ImageTk.PhotoImage(img)
        b1=Button(frame,command=self.register_data,image=self.photoimage, borderwidth=0, cursor="hand2")
        b1.place(x=10,y=420,width=250)
        
        
        
        img1= Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images\loginpng.png")
        img1=img1.resize((200,50),Image.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        b1=Button(frame,image=self.photoimage1, borderwidth=0, cursor="hand2")
        b1.place(x=330,y=420,width=250)
        
       # ********** function declaration***************
    def register_data(self):
        ######
           if self.var_fname.get()=="" or self.var_email.get()=="" or self.var_sequirityQ.get()=="select":
               messagebox.showerror("error","All fields are required")
           elif self.var_pass.get()!=self.var_confpass.get():
               messagebox.showerror("Error","password and conform password")
           elif self.var_check.get()==0:
               messagebox.showerror("Error","please agree our terms and condition")
           else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
            my_cursor=conn.cursor()
            query=("select * from register where email=%s")
            value=(self.var_email.get(),)
            my_cursor.execute(query,value)
            
            row=my_cursor.fetchone()
            if row!=None:
                messagebox.showerror("Error","user already exists ,please try another email")
            else:
                my_cursor.execute("insert into register values(%s,%s,%s,%s,%s,%s,%s)",(
                    self.var_fname.get(),
                    self.var_lname.get(),
                    self.var_contact.get(),
                    self.var_email.get(),
                    self.var_sequirityQ.get(),
                    self.var_sequirityA.get(),
                    self.var_pass.get()
            
            
                ))    
            conn.commit()
            conn.close()
            messagebox.showinfo("sucess","register sucessful")        
            
            
                           
       
import __main__
from tkinter import *
from PIL import Image , ImageTk
from customer import Cust_win
from room import Roombooking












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
        
        
        
        
        cust_btn=Button(btn_frame , text = "CUSTOMER", command=self.cust_details,width=22, font=("times new roman" ,14,'bold'),bg="black",fg="gold" ,bd=4, cursor="hand1")
        cust_btn.grid(row=0, column=0,pady=1)
        
        
        
        room_btn=Button(btn_frame , text = "ROOM",command=self.roombooking,width=22, font=("times new roman" ,14,'bold'),bg="black",fg="gold" ,bd=4, cursor="hand1")
        room_btn.grid(row=1, column=0,pady=1)
        
        
        details_btn=Button(btn_frame , text = "DETAILS",width=22, font=("times new roman" ,14,'bold'),bg="black",fg="gold" ,bd=4, cursor="hand1")
        details_btn.grid(row=2, column=0,pady=1)
        
        
        report_btn=Button(btn_frame , text = "REPORT",width=22, font=("times new roman" ,14,'bold'),bg="black",fg="gold" ,bd=4, cursor="hand1")
        report_btn.grid(row=3, column=0,pady=1)
        
        logout_btn=Button(btn_frame , text = "LOGOUT",width=22, font=("times new roman" ,14,'bold'),bg="black",fg="gold" ,bd=4, cursor="hand1")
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
    
            
        
      
        
        
        
        
        
        
        
        




if __name__  == "__main__":
    root = Tk()
    obj= HotelmanagementSystem(root)
    root.mainloop()               
               
           
           
        
        
        
        
        
         
         
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
if __name__ == "__main__":
    root = Tk()
    app=Register(root)
    root.mainloop()        
        