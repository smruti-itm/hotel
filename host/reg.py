from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk
import random
import mysql.connector
from tkinter import messagebox


class Cust_win:

    def __init__(self, root):
        self.root = root
        self.root.title("hotel management system")
        self.root.geometry("1295x550+230+220")

        self.var_ref = StringVar()
        x = random.randint(1000, 9999)
        self.var_ref.set(str(x))

        self.var_cust_name = StringVar()
        self.var_mother = StringVar()
        self.var_gender = StringVar()
        self.var_post = StringVar()
        self.var_mobile = StringVar()
        self.var_email = StringVar()
        self.var_nationality = StringVar()
        self.var_address = StringVar()
        self.var_id_proof = StringVar()
        self.var_id_number = StringVar()

        lbl_title = Label(self.root, text="ADD CUSTOMER DETAILS",
                          font=("times new roman", 18, 'bold'),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1295, height=50)

        img2 = Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images\logohotel.png")
        img2 = img2.resize((100, 40), Image.LANCZOS)
        self.photoImg2 = ImageTk.PhotoImage(img2)

        lblimg = Label(self.root, image=self.photoImg2, bd=0, relief=RIDGE)
        lblimg.place(x=5, y=2, width=100, height=40)

        labelFrameleft = LabelFrame(self.root, bd=2, relief=RIDGE,
                                   text="CustomerDetails",
                                   font=("times new roman", 12, 'bold'), padx=2)
        labelFrameleft.place(x=5, y=50, width=425, height=490)

        lbl_cust_ref = Label(labelFrameleft, text="Customer Ref",
                             font=("times new roman", 12, "bold"), padx=2, pady=6)
        lbl_cust_ref.grid(row=0, column=0, sticky=W)

        entry_ref = ttk.Entry(labelFrameleft, textvariable=self.var_ref,
                              width=29, font=("times new roman", 13, "bold"),
                              state="readonly")
        entry_ref.grid(row=0, column=1)

        cname = Label(labelFrameleft, text="Customer Name",
                      font=("arial", 12, "bold"), padx=2, pady=6)
        cname.grid(row=1, column=0, sticky=W)

        txtcname = ttk.Entry(labelFrameleft, textvariable=self.var_cust_name,
                             width=29, font=("arial", 13, "bold"))
        txtcname.grid(row=1, column=1)

        lblmname = Label(labelFrameleft, text="Mother name",
                         font=("arial", 12, "bold"), padx=2, pady=6)
        lblmname.grid(row=2, column=0, sticky=W)

        txtmname = ttk.Entry(labelFrameleft, textvariable=self.var_mother,
                             width=29, font=("arial", 13, "bold"))
        txtmname.grid(row=2, column=1)

        label_gender = Label(labelFrameleft, text="Gender",
                             font=("arial", 12, "bold"), padx=2, pady=6)
        label_gender.grid(row=3, column=0, sticky=W)

        combo_gender = ttk.Combobox(labelFrameleft, textvariable=self.var_gender,
                                   font=("arial", 12, "bold"),
                                   width=27, state="readonly")
        combo_gender["value"] = ("male", "female", "other")
        combo_gender.current(0)
        combo_gender.grid(row=3, column=1)

        lblpostcode = Label(labelFrameleft, text="post code",
                            font=("arial", 12, "bold"), padx=2, pady=6)
        lblpostcode.grid(row=4, column=0, sticky=W)

        txtpostcode = ttk.Entry(labelFrameleft, textvariable=self.var_post,
                                width=29, font=("arial", 13, "bold"))
        txtpostcode.grid(row=4, column=1)

        lblmobile = Label(labelFrameleft, text="mobile",
                          font=("arial", 12, "bold"), padx=2, pady=6)
        lblmobile.grid(row=5, column=0, sticky=W)

        txtmobile = ttk.Entry(labelFrameleft, textvariable=self.var_mobile,
                              width=29, font=("arial", 13, "bold"))
        txtmobile.grid(row=5, column=1)

        lblemail = Label(labelFrameleft, text="email",
                         font=("arial", 12, "bold"), padx=2, pady=6)
        lblemail.grid(row=6, column=0, sticky=W)

        txtemail = ttk.Entry(labelFrameleft, textvariable=self.var_email,
                             width=29, font=("arial", 13, "bold"))
        txtemail.grid(row=6, column=1)

        lblnationality = Label(labelFrameleft, text="nationailty",
                               font=("arial", 12, "bold"), padx=2, pady=6)
        lblnationality.grid(row=7, column=0, sticky=W)

        combo_nationality = ttk.Combobox(labelFrameleft,
                                        textvariable=self.var_nationality,
                                        font=("arial", 12, "bold"),
                                        width=27, state="readonly")
        combo_nationality["value"] = ("Indian", "America", "Japan")
        combo_nationality.current(0)
        combo_nationality.grid(row=7, column=1)

        lblIdproof = Label(labelFrameleft, text="Id proof type",
                           font=("arial", 12, "bold"), padx=2, pady=6)
        lblIdproof.grid(row=8, column=0, sticky=W)

        combo_id = ttk.Combobox(labelFrameleft,
                                textvariable=self.var_id_proof,
                                font=("arial", 12, "bold"),
                                width=27, state="readonly")
        combo_id["value"] = (" ", "Adharcard", "DrivingLicence", "passport")
        combo_id.current(0)
        combo_id.grid(row=8, column=1)

        lblIdNumber = Label(labelFrameleft, text="Id number",
                            font=("arial", 12, "bold"), padx=2, pady=6)
        lblIdNumber.grid(row=9, column=0, sticky=W)

        txtIdnumber = ttk.Entry(labelFrameleft,
                                textvariable=self.var_id_number,
                                width=29, font=("arial", 13, "bold"))
        txtIdnumber.grid(row=9, column=1)

        lblAddress = Label(labelFrameleft, text="Address",
                           font=("arial", 12, "bold"), padx=2, pady=6)
        lblAddress.grid(row=10, column=0, sticky=W)

        txtAddress = ttk.Entry(labelFrameleft,
                               textvariable=self.var_address,
                               width=29, font=("arial", 13, "bold"))
        txtAddress.grid(row=10, column=1)

        btn_frame = Frame(labelFrameleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=400, width=412, height=40)

        btnAdd = Button(btn_frame, text="Add", command=self.add_data,
                        font=("arial", 13, "bold"),
                        bg="black", fg="gold", width=10)
        btnAdd.grid(row=0, column=0, padx=1)

        btnUpdate = Button(btn_frame, text="Update",command=self.update,
                           font=("arial", 13, "bold"),
                           bg="black", fg="gold", width=10)
        btnUpdate.grid(row=0, column=1, padx=1)

        btnDelete = Button(btn_frame, text="Delete",command=self.mDelete,
                           font=("arial", 13, "bold"),
                           bg="black", fg="gold", width=10)
        btnDelete.grid(row=0, column=2, padx=1)

        btnReset = Button(btn_frame, text="Reset",command=self.reset,
                          font=("arial", 13, "bold"),
                          bg="black", fg="gold", width=9)
        btnReset.grid(row=0, column=3, padx=1)

        Table_Frame = LabelFrame(self.root, bd=2, relief=RIDGE,
                                 text="View Details And Search System",
                                 font=("times new roman", 12, 'bold'), padx=2)
        Table_Frame.place(x=435, y=50, width=860, height=490)

        lblSearchBy = Label(Table_Frame, text="Search by",
                             bg="red", fg="white",
                             font=("arial", 12, "bold"))
        lblSearchBy.grid(row=0, column=0, sticky=W, padx=2)
        self.serch_var=StringVar()

        combo_serach = ttk.Combobox(Table_Frame,textvariable=self.serch_var,
                                font=("arial", 12, "bold"),
                                width=24, state="readonly")
        combo_serach["value"] = ("Samsong ", "Ref", "Mobile")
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
        details_table.place(x=0, y=50, width=860, height=350)

        scroll_x = ttk.Scrollbar(details_table, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(details_table, orient=VERTICAL)

        self.Cust_Details_Table = ttk.Treeview(
            details_table,
            columns=("ref", "name", "mother", "gender", "post",
                     "mobile", "email", "nationality",
                     "idproof", "idnumber", "address"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.Cust_Details_Table.xview)
        scroll_y.config(command=self.Cust_Details_Table.yview)

        self.Cust_Details_Table.heading("ref", text="Refer no")
        self.Cust_Details_Table.heading("name", text="name")
        self.Cust_Details_Table.heading("mother", text="mother name")
        self.Cust_Details_Table.heading("gender", text="gender")
        self.Cust_Details_Table.heading("post", text="postcode")
        self.Cust_Details_Table.heading("mobile", text="Mobile")
        self.Cust_Details_Table.heading("email", text="Email")
        self.Cust_Details_Table.heading("nationality", text="nationality")
        self.Cust_Details_Table.heading("idproof", text="Id proof")
        self.Cust_Details_Table.heading("idnumber", text="Id number")
        self.Cust_Details_Table.heading("address", text="Address")

        self.Cust_Details_Table["show"] = "headings"

        self.Cust_Details_Table.pack(fill=BOTH, expand=1)
        self.Cust_Details_Table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()

    def add_data(self):
        if self.var_mobile.get() == " " or self.var_mother.get() == "":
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
                    "insert into customer values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (
                        self.var_ref.get(),
                        self.var_cust_name.get(),
                        self.var_mother.get(),
                        self.var_gender.get(),
                        self.var_post.get(),
                        self.var_mobile.get(),
                        self.var_email.get(),
                        self.var_nationality.get(),   # ✅ fixed
                        self.var_id_proof.get(),
                        self.var_id_number.get(),
                        self.var_address.get()
                    )
                )

                conn.commit()
                self.fetch_data()
                conn.close()

                messagebox.showinfo("sucess", "customer has been added", parent=self.root)

            except Exception as es:
                
                
    
    
    
                messagebox.showwarning("warning", f"some thing went wrong:{str(es)}", parent=self.root)
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from customer")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.Cust_Details_Table.delete=("self.Cust_Details_Table.get_children()")
            for i in rows:
                self.Cust_Details_Table.insert("",END,values=i)
            conn.commit()
        conn.close()
    def get_cursor(self,event=""):
        cursor_row=self.Cust_Details_Table.focus()
        content=self.Cust_Details_Table.item(cursor_row)
        row=content["values"]
        self.var_ref.set(row[0]),
        self.var_cust_name.set(row[1]),
        self.var_mother.set(row[2]),
        self.var_gender.set(row[3]),
        self.var_post.set(row[4]),
        self.var_mobile.set(row[5]),
        self.var_email.set(row[6]),
        self.var_nationality.set(row[7]),
        self.var_id_proof.set(row[8]),
        self.var_id_number.set(row[9]),
        self.var_address.set(row[10])
    def update(self):
        if self.var_mobile.get()=="":
            messagebox.showerror("error", "please  enter mobile number",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
            my_cursor=conn.cursor()
            my_cursor.execute("update customer set name=%s,mother=%s,gender=%s,post=%s,mobile=%s,email=%s,nationality=%s,idproof=%s,idnumber=%s,address=%s where ref=%s",(
                
                        self.var_cust_name.get(),
                        self.var_mother.get(),
                        self.var_gender.get(),
                        self.var_post.get(),
                        self.var_mobile.get(),
                        self.var_email.get(),
                        self.var_nationality.get(),   # ✅ fixed
                        self.var_id_proof.get(),
                        self.var_id_number.get(),
                        self.var_address.get(),
                        self.var_ref.get()
            ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("update","customer details hasbeen update sucessfully")
    def mDelete(self):
        mDelete=messagebox.askyesno("hotel management system","do you want delete this customer", parent=self.root)
        if mDelete>0:
            conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
            my_cursor=conn.cursor()
            query="delete  from customer  where ref=%s"
            value=(self.var_ref.get(),)
            my_cursor.execute(query,value)
        else:
            if not mDelete:
                return
        conn.commit()
        self.fetch_data()
        conn.close()
        
        
        
    def reset(self):
       # self.var_ref.set(" "),
        self.var_cust_name.set(" "),
        self.var_mother.set(" "),
        #self.var_gender.set(" "),
        self.var_post.set(" "),
        self.var_mobile.set(" "),
        self.var_email.set(" "),
        #self.var_nationality.set(" "),
        self.var_id_proof.set(" "),
        self.var_id_number.set(" "),
        self.var_address.set(" ")
        
        x = random.randint(1000, 9999)
        self.var_ref.set(str(x)) 
        
        
    def fetch_data(self):
        conn = mysql.connector.connect(
        host="localhost",
        username="root",
        password="Smruti@1234",
        database="hotelmanagementsystem"
    )
        
            # ✅ FIXED LINE ONLY
            
            
        
    
        
    
    
    
    
        
                
            
                
        
                        
        
                    


if __name__ == "__main__":
    root = Tk()
    obj = Cust_win(root)
    root.mainloop()