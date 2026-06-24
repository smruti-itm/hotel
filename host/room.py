from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk
import random
from time import strftime
from datetime  import datetime
import mysql.connector
from tkinter import messagebox

class Roombooking:
    

    def __init__(self, root):
        self.root = root
        self.root.title("hotel management system")
        self.root.geometry("1295x550+230+220")
        
        
        self.var_contact=StringVar()
        self.var_checkin=StringVar()
        self.var_checkout=StringVar()
        self.var_roomtype=StringVar()
        self.var_roomavalible=StringVar()
        self.var_meal=StringVar()
        self.var_noofdays=StringVar()
        self.var_paidtax=StringVar()
        self.var_actualtotal=StringVar()
        self.var_total=StringVar()
        
        
        
        
        
        lbl_title = Label(self.root, text="ROOMBOOKING DETAILS",
                          font=("times new roman", 18, 'bold'),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1295, height=50)

        img2 = Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images\logohotel.png")
        img2 = img2.resize((100, 40), Image.LANCZOS)
        self.photoImg2 = ImageTk.PhotoImage(img2)

        lblimg = Label(self.root, image=self.photoImg2, bd=0, relief=RIDGE)
        lblimg.place(x=5, y=2, width=100, height=40)
        
        
        
        labelFrameleft = LabelFrame(self.root, bd=2, relief=RIDGE,
                                   text="Roombooking Details",
                                   font=("times new roman", 12, 'bold'), padx=2)
        labelFrameleft.place(x=5, y=50, width=425, height=490)
        
        lbl_cust_contact = Label(labelFrameleft, text="Customer Contact",
                             font=("times new roman", 12, "bold"), padx=2, pady=6)
        lbl_cust_contact.grid(row=0, column=0, sticky=W)

        entry_contact = ttk.Entry(labelFrameleft, textvariable=self.var_contact,
                              width=20, font=("times new roman", 13, "bold")
                              )
        entry_contact.grid(row=0, column=1,sticky=W)
        
        
        
        #fetch data button
        btnFetchData= Button(labelFrameleft, text="fetch data",command=self.fetch_contact,
                        font=("arial", 10, "bold"),
                        bg="black", fg="gold", width=10)
        btnFetchData.place(x=330,y=4)
        
        
        #check in date
        
        check_in_date= Label(labelFrameleft, text="Check_in Date",
                             font=("times new roman", 12, "bold"), padx=2, pady=6)
        check_in_date.grid(row=1, column=0, sticky=W)

        txtcheck_in_date= ttk.Entry(labelFrameleft, textvariable=self.var_checkin,
                              width=29, font=("times new roman", 13, "bold")
                        )
        txtcheck_in_date.grid(row=1, column=1)
        
        
        #check out date
        
        lbl_Check_out= Label(labelFrameleft, text="Check_Out Date",
                             font=("times new roman", 12, "bold"), padx=2, pady=6)
        lbl_Check_out.grid(row=2, column=0, sticky=W)

        txt_Check_out_date= ttk.Entry(labelFrameleft,textvariable=self.var_checkout,
                              width=29, font=("times new roman", 13, "bold")
                              )
        txt_Check_out_date.grid(row=2, column=1)
        
        
        
        #room type
        label_RoomType= Label(labelFrameleft, text="Roomtype",
                             font=("times new roman", 12, "bold"), padx=2, pady=6)
        label_RoomType.grid(row=3, column=0, sticky=W)
        
        conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
        my_cursor=conn.cursor()
        
        my_cursor.execute("SELECT roomtype FROM details")
        ide = my_cursor.fetchall()

        combo_RoomType=ttk.Combobox(labelFrameleft,textvariable=self.var_roomtype,font=("arial",11,"bold"),width=27,)
        combo_RoomType["value"]=ide
        combo_RoomType.current(0)
        combo_RoomType.grid(row=3,column=1)
        
        
        #avalable room
        
        lblRoomAvailable= Label(labelFrameleft, text="Avaliable Room",
                             font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblRoomAvailable.grid(row=4, column=0, sticky=W)
        
        #txtRoomAvailable= ttk.Entry(labelFrameleft,textvariable=self.var_roomavalible,
                              #width=29, font=("times new roman", 13, "bold")
                              #)
        #txtRoomAvailable.grid(row=4, column=1)
        
        
        conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
        my_cursor=conn.cursor()
        
        my_cursor.execute("SELECT Roomno FROM details")
        rows = my_cursor.fetchall()
        
        combo_RoomNo=ttk.Combobox(labelFrameleft,textvariable=self.var_roomavalible,font=("arial",11,"bold"),width=27,)
        combo_RoomNo["value"]=rows
        combo_RoomNo.current(0)
        combo_RoomNo.grid(row=4,column=1)
        
        
        
        
        
        #meal
        lblMeal= Label(labelFrameleft, text="Meal",
                             font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblMeal.grid(row=5, column=0, sticky=W)
        
        txtMeal= ttk.Entry(labelFrameleft,textvariable=self.var_meal,
                              width=29, font=("times new roman", 13, "bold")
                              )
        txtMeal.grid(row=5, column=1)
        
        
        #no of days
        lblNoOfDay= Label(labelFrameleft, text="No of Days",
                             font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblNoOfDay.grid(row=6, column=0, sticky=W)
        
        txtNoOfDay= ttk.Entry(labelFrameleft,textvariable=self.var_noofdays,
                              width=29, font=("times new roman", 13, "bold")
                              )
        txtNoOfDay.grid(row=6, column=1)
        
        
        
        
        
        
        lblNoOfDay= Label(labelFrameleft, text="Paid tax",
                             font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblNoOfDay.grid(row=7, column=0, sticky=W)
        
        txtNoOfDay= ttk.Entry(labelFrameleft,textvariable=self.var_paidtax,
                              width=29, font=("times new roman", 13, "bold")
                              )
        txtNoOfDay.grid(row=7, column=1)
        
        
        
        
        
        
        lblNoOfDay= Label(labelFrameleft, text="Sub Total",
                             font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblNoOfDay.grid(row=8, column=0, sticky=W)
        
        txtNoOfDay= ttk.Entry(labelFrameleft,textvariable=self.var_actualtotal,
                              width=29, font=("times new roman", 13, "bold")
                              )
        txtNoOfDay.grid(row=8, column=1)
        
        
        
        
        lblIdNumber= Label(labelFrameleft, text="Total cost",
                             font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblIdNumber.grid(row=9, column=0, sticky=W)
        
        txtIdNumber= ttk.Entry(labelFrameleft,textvariable=self.var_total,
                              width=29, font=("times new roman", 13, "bold")
                              )
        txtIdNumber.grid(row=9, column=1)
        
        #   bill button
        
        
        
        
        
        btnBill = Button(labelFrameleft, text="Bill",command=self.total,
                        font=("arial", 13, "bold"),
                        bg="black", fg="gold", width=10)
        btnBill.grid(row=10, column=0, padx=1,sticky=W)
        
       
        btnPrint = Button(labelFrameleft, text="Print", command=self.print_bill,
                  font=("arial", 13, "bold"),
                  bg="black", fg="gold", width=10)
        btnPrint.grid(row=10, column=1, padx=1, sticky=W)
        
        
        
        
        btn_frame = Frame(labelFrameleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=400, width=412, height=40)
        
        btnAdd = Button(btn_frame, text="Add",command=self.add_data, 
                        font=("arial", 13, "bold"),
                        bg="black", fg="gold", width=10)
        btnAdd.grid(row=0, column=0, padx=1)

        btnUpdate = Button(btn_frame, text="Update",command=self.update,
                           font=("arial", 13, "bold"),
                           bg="black", fg="gold", width=10)
        btnUpdate.grid(row=0, column=1, padx=1)

        btnDelete = Button(btn_frame, text="Delete", command=self.mDelete,
                           font=("arial", 13, "bold"),
                           bg="black", fg="gold", width=10)
        btnDelete.grid(row=0, column=2, padx=1)

        btnReset = Button(btn_frame, text="Reset", command=self.reset,
                          font=("arial", 13, "bold"),
                          bg="black", fg="gold", width=9)
        btnReset.grid(row=0, column=3, padx=1)
        
        
        
        
        
        # ... image
        img3 = Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images\bed.jpg")
        img3 = img3.resize((550, 300), Image.LANCZOS)
        self.photoImg3 = ImageTk.PhotoImage(img3)

        lblimg = Label(self.root, image=self.photoImg3, bd=0, relief=RIDGE)
        lblimg.place(x=765, y=55, width=520, height=300)
        
        
        
        
        Table_Frame = LabelFrame(self.root, bd=2, relief=RIDGE,
                                 text="View Details And Search System",
                                 font=("times new roman", 12, 'bold'), padx=2)
        Table_Frame.place(x=435, y=280, width=860, height=260)

        lblSearchBy = Label(Table_Frame, text="Search by",
                             bg="red", fg="white",
                             font=("arial", 12, "bold"))
        lblSearchBy.grid(row=0, column=0, sticky=W, padx=2)
        self.serch_var=StringVar()

        combo_serach = ttk.Combobox(Table_Frame,textvariable=self.serch_var,
                                font=("arial", 12, "bold"),
                                width=24, state="readonly")
        combo_serach["value"] = ("contact", "room")
        combo_serach.current(0)
        combo_serach.grid(row=0, column=1, padx=2)
        self.txt_search = StringVar()

        txtSearch = ttk.Entry(Table_Frame,textvariable=self.txt_search,
                              width=24, font=("arial", 13, "bold"))
        txtSearch.grid(row=0, column=2, padx=2)

        btnSearch = Button(Table_Frame, text="search",command=self.search,
                            font=("arial", 13, "bold"),
                            bg="black", fg="gold", width=10)
        btnSearch.grid(row=0, column=3, padx=1)
        btnShowall = Button(Table_Frame, text="Show All",command=self.fetch_data,
                             font=("arial", 13, "bold"),
                             bg="black", fg="gold", width=10)
        btnShowall.grid(row=0, column=4, padx=1)
        
        details_table = Frame(Table_Frame, bd=2, relief=RIDGE)
        details_table.place(x=0, y=50, width=860, height=170)

        scroll_x = ttk.Scrollbar(details_table, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(details_table, orient=VERTICAL)

        self.room_table = ttk.Treeview(
            details_table,
            columns=("contact", "checkin", "checkout", "roomtype", "roomavalible",
                     "meal", "noofdays"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)

        self.room_table.heading("contact", text="Contact")
        self.room_table.heading("checkin", text="Check_in")
        self.room_table.heading("checkout", text="Check_out")
        self.room_table.heading("roomtype", text="Room_type")
        self.room_table.heading("roomavalible", text="Room No")
        self.room_table.heading("meal", text="Meal")
        self.room_table.heading("noofdays", text="NoOfDays")
        

        self.room_table["show"] = "headings"

        self.room_table.column("contact",width=100 )
        self.room_table.column("checkin", width=100 )
        self.room_table.column("checkout", width=100 )
        self.room_table.column("roomtype",width=100 )
        self.room_table.column("roomavalible",width=100 )
        self.room_table.column("meal",width=100  )
        self.room_table.column("noofdays",width=100  )
        self.room_table.pack(fill=BOTH, expand=1)
        
        self.room_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()
        
        
        
        
    def add_data(self):
        
        if self.var_contact.get() == " " or self.var_checkin.get() == "":
            messagebox.showerror("error", "all fields are required", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="Smruti@1234",
                    database="hotelmanagementsystem"
                )
                my_cursor = conn.cursor()

                my_cursor.execute(
                    "insert into  room values(%s,%s,%s,%s,%s,%s,%s)",
                    (
                                                           self.var_contact.get(),
                                                           self.var_checkin.get(),
                                                           self.var_checkout.get(),
                                                           self.var_roomtype.get(),
                                                           self.var_roomavalible.get(),
                                                           self.var_meal.get(),
                                                           self.var_noofdays.get()
                                                           
                    )
                        
                )

                conn.commit()
                self.fetch_data()
                conn.close()

                messagebox.showinfo("sucess", " Room  Booked", parent=self.root)

            except Exception as es:
                messagebox.showwarning("warning", f"some thing went wrong:{str(es)}", parent=self.root)
   
    def fetch_data(self):
         conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
         my_cursor=conn.cursor()
         my_cursor.execute("select * from room")
         rows=my_cursor.fetchall()
         if len(rows)!=0:
            # ✅ FIXED THIS LINE
            self.room_table.delete(*self.room_table.get_children())
            for i in rows:
                self.room_table.insert("",END,values=i)
            conn.commit()
         conn.close()
         
    def get_cursor(self,event=""):
        cursor_row=self.room_table.focus()
        content=self.room_table.item(cursor_row)
        row=content["values"]
        
        self.var_contact.set(row[0])
        self.var_checkin.set(row[1])
        self.var_checkout.set(row[2])
        self.var_roomtype.set(row[3])
        self.var_roomavalible.set(row[4])
        self.var_meal.set(row[5])
        self.var_noofdays.set(row[6])
        
    def update(self):
        if self.var_contact.get()=="":
            messagebox.showerror("error", "please  enter mobile number",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
            my_cursor=conn.cursor()
            my_cursor.execute("update room set  check_in =%s,check_out=%s,roomtype=%s, roomavalible=%s,meal=%s, noOfDays=%s where Contact =%s",(
                
                self.var_checkin.get(),
                self.var_checkout.get(),
                self.var_roomtype.get(),
                self.var_roomavalible.get(),
                self.var_meal.get(),
                self.var_noofdays.get(),
                self.var_contact.get()
            ))
                        
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("update","room details hasbeen update sucessfully") 
            
            
    def mDelete(self):
         mDelete=messagebox.askyesno("hotel management system","do you want delete this customer", parent=self.root)
         if mDelete>0:
            conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
            my_cursor=conn.cursor()
            query="delete  from  room where Contact=%s"
            value=(self.var_contact.get(),)
            my_cursor.execute(query,value)
         else:
            if not mDelete:
                return
         conn.commit()
         self.fetch_data()
         conn.close()
              
        
    def reset(self):
        
        self.var_contact.set(""),
        self.var_checkin.set(""),
        self.var_checkout.set(""),
        self.var_roomtype.set(""),
        self.var_roomavalible.set(""),
        self.var_meal.set(""),
        self.var_noofdays.set("")
        self.var_noofdays=set("")
        self.var_paidtax=set("")
        self.var_actualtotal=set("")
        self.var_total=set("")
        
            
              
            
               
        
        
           
        
       
        

    def fetch_contact(self):
        if self.var_contact.get()=="":
            messagebox.showerror("Error","please enter contact number",parent=self.root)
             
        else:
            
            conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
            my_cursor=conn.cursor()
            query=("select Name  from customer  where mobile=%s")
            value=(self.var_contact.get().strip(),)
            my_cursor.execute(query,value)
            row= my_cursor.fetchone()
            
            
            if row == None:
                messagebox.showerror("error","this number not found",parent=self.root)
            else:
                conn.commit()
                conn.close()
                
                
                showDataframe = Frame(self.root,bd=4,relief=RIDGE,padx=2)
                showDataframe.place(x=450, y=55,width=300,height=180)
                lblName = Label(showDataframe,text="Name:",font=("arial",12,"bold"))
                lblName.place(x=0,y=0)
                
                lbl=Label(showDataframe,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=0)
                
                
                
                conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
                my_cursor=conn.cursor()
                query=("select gender  from customer where mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row= my_cursor.fetchone()
                
                lblGender= Label(showDataframe,text="Gender",font=("arial",12,"bold"))
                lblGender.place(x=0,y=30)
                
                lbl2=Label(showDataframe,text=row,font=("arial",12,"bold"))
                lbl2.place(x=90,y=30)
                
                
                
                
                
                conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
                my_cursor=conn.cursor()
                query=("select Email  from customer where mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row= my_cursor.fetchone()
                
                lblemail= Label(showDataframe,text="Email",font=("arial",12,"bold"))
                lblemail.place(x=0,y=60)
                
                lbl3=Label(showDataframe,text=row,font=("arial",12,"bold"))
                lbl3.place(x=90,y=60)
                
                
                
                
                conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
                my_cursor=conn.cursor()
                query=("select nationality from customer where mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row= my_cursor.fetchone()
                
                lblNationality= Label(showDataframe,text="Nationalty",font=("arial",12,"bold"))
                lblNationality.place(x=0,y=90)
                
                lbl4=Label(showDataframe,text=row,font=("arial",12,"bold"))
                lbl4.place(x=90,y=90)
                
                
                
                
                conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
                my_cursor=conn.cursor()
                query=("select address from customer where mobile=%s")
                value=(self.var_contact.get(),)
                my_cursor.execute(query,value)
                row= my_cursor.fetchone()
                
                lbladdress= Label(showDataframe,text="Address",font=("arial",12,"bold"))
                lbladdress.place(x=0,y=120)
                
                lbl5=Label(showDataframe,text=row,font=("arial",12,"bold"))
                lbl5.place(x=90,y=90)
    def search(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
        my_cursor=conn.cursor()
        my_cursor.execute("SELECT * FROM room WHERE " + str(self.serch_var.get()) + " LIKE'%"+str(self.txt_search.get())+"%'")
        
        rows = my_cursor.fetchall()
        if len(rows)!=0:
            self.room_table.delete(*self.room_table.get_children())
            for i in rows:
                self.room_table.insert("",END,values=i)
            conn.commit()    
        conn.close()             
                
                
                
                
    def total(self):
        
        inDate=self.var_checkin.get()
        outDate=self.var_checkout.get()
        inDate=datetime.strptime(inDate,"%d-%m-%Y")
        outDate=datetime.strptime(outDate,"%d-%m-%Y")
        self.var_noofdays.set(abs(outDate-inDate).days)
        if (self.var_meal.get()=="breakfast"and self.var_roomtype.get()=="double"):
            q1=float(100)
            q2=float(200)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3+q4)
            Tax="Rs." + str("%.2f"%((q5)*0.1))
            ST = "Rs." + str("%.2f"%((q5)))
            TT= "Rs." + str("%.2f"%(q5+((q5)*0.1)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
        elif(self.var_meal.get()=="breakfast"and self.var_roomtype.get()=="single"):
            q1=float(100)
            q2=float(200)
            q3=float(self.var_noofdays.get())
            q4=float(q1+q2)
            q5=float(q3+q4)
            Tax="Rs." + str("%.2f"%((q5)*0.1))
            ST = "Rs." + str("%.2f"%((q5)))
            TT= "Rs." + str("%.2f"%(q5+((q5)*0.1)))
            self.var_paidtax.set(Tax)
            self.var_actualtotal.set(ST)
            self.var_total.set(TT)
            
    def print_bill(self):
        if self.var_contact.get() == "":
            
            messagebox.showerror("Error", "Please fetch customer details first", parent=self.root)
            return
        
        

        bill_text = f"""
        HOTEL MANAGEMENT SYSTEM
        Contact: {self.var_contact.get()}
        Check-in: {self.var_checkin.get()}
        Check-out: {self.var_checkout.get()}
        Room Type: {self.var_roomtype.get()}
        Room No: {self.var_roomavalible.get()}
        Meal: {self.var_meal.get()}
        No of Days: {self.var_noofdays.get()}

        Sub Total: {self.var_actualtotal.get()}
        Tax: {self.var_paidtax.get()}
        Total: {self.var_total.get()}
    """
        
        with open("bill.txt", "w") as f:
            
            f.write(bill_text)

            messagebox.showinfo("Success", "Bill saved successfully as bill.txt", parent=self.root)

    
   
          
        
             
                
            
                    
                
                
                
                
                   
                
                
                   
        
        
        
        
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
        
        
if __name__ == "__main__":
    root = Tk()
    obj = Roombooking(root)
    root.mainloop()        