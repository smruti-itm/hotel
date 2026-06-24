from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector


class DetailsRoom:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x550+230+220")

        # ================== VARIABLES ==================
        self.var_floor = StringVar()
        self.var_roomno = StringVar()
        self.var_roomtype = StringVar()

        # ================== TITLE ==================
        lbl_title = Label(self.root, text="ROOM BOOKING DETAILS",
                          font=("times new roman", 18, 'bold'),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1295, height=50)

        # ================== IMAGE ==================
        try:
            img2 = Image.open(r"C:\Users\SMRUTI\Desktop\host\hotel images\logohotel.png")
            img2 = img2.resize((100, 40), Image.LANCZOS)
            self.photoImg2 = ImageTk.PhotoImage(img2)

            lblimg = Label(self.root, image=self.photoImg2, bd=0, relief=RIDGE)
            lblimg.place(x=5, y=2, width=100, height=40)
        except:
            pass  # ignore if image not found

        # ================== LEFT FRAME ==================
        labelFrameleft = LabelFrame(self.root, bd=2, relief=RIDGE,
                                   text="New Room Add",
                                   font=("times new roman", 12, 'bold'), padx=2)
        labelFrameleft.place(x=5, y=50, width=540, height=350)

        # Floor
        Label(labelFrameleft, text="Floor",
              font=("times new roman", 12, "bold")).grid(row=0, column=0, padx=10, pady=5, sticky=W)

        ttk.Entry(labelFrameleft, textvariable=self.var_floor,
                  width=20, font=("times new roman", 13, "bold")
                  ).grid(row=0, column=1)

        # Room No
        Label(labelFrameleft, text="Room No",
              font=("times new roman", 12, "bold")).grid(row=1, column=0, padx=10, pady=5, sticky=W)

        ttk.Entry(labelFrameleft, textvariable=self.var_roomno,
                  width=20, font=("times new roman", 13, "bold")
                  ).grid(row=1, column=1)

        # Room Type
        Label(labelFrameleft, text="Room Type",
              font=("times new roman", 12, "bold")).grid(row=2, column=0, padx=10, pady=5, sticky=W)

        ttk.Entry(labelFrameleft, textvariable=self.var_roomtype,
                  width=20, font=("times new roman", 13, "bold")
                  ).grid(row=2, column=1)

        # ================== BUTTONS ==================
        btn_frame = Frame(labelFrameleft, bd=2, relief=RIDGE)
        btn_frame.place(x=0, y=200, width=420, height=40)

        Button(btn_frame, text="Add", command=self.add_data,
               font=("arial", 13, "bold"),
               bg="black", fg="gold", width=10).grid(row=0, column=0)

        Button(btn_frame, text="Reset", command=self.reset_data,
               font=("arial", 13, "bold"),
               bg="black", fg="gold", width=10).grid(row=0, column=1)

        # ================== TABLE ==================
        Table_Frame = LabelFrame(self.root, bd=2, relief=RIDGE,
                                 text="Show Room Details",
                                 font=("times new roman", 12, 'bold'))
        Table_Frame.place(x=600, y=55, width=600, height=360)

        scroll_x = ttk.Scrollbar(Table_Frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(Table_Frame, orient=VERTICAL)

        self.room_table = ttk.Treeview(
            Table_Frame,
            columns=("floor", "roomno", "roomtype"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.room_table.xview)
        scroll_y.config(command=self.room_table.yview)

        self.room_table.heading("floor", text="Floor")
        self.room_table.heading("roomno", text="Room No")
        self.room_table.heading("roomtype", text="Room Type")

        self.room_table["show"] = "headings"

        self.room_table.column("floor", width=100)
        self.room_table.column("roomno", width=100)
        self.room_table.column("roomtype", width=100)

        self.room_table.pack(fill=BOTH, expand=1)

        self.fetch_data()

    # ================== DATABASE FUNCTIONS ==================

    def add_data(self):
        if self.var_floor.get() == "" or self.var_roomno.get() == "" or self.var_roomtype.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return

        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Smruti@1234",
                database="hotelmanagementsystem"
            )
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO details (floor, roomno, roomtype) VALUES (%s, %s, %s)",
                (
                    self.var_floor.get(),
                    self.var_roomno.get(),
                    self.var_roomtype.get()
                )
            )

            conn.commit()
            conn.close()

            self.fetch_data()
            self.reset_data()

            messagebox.showinfo("Success", "Room added successfully", parent=self.root)

        except Exception as e:
            messagebox.showerror("Error", f"Database error: {e}", parent=self.root)

    def fetch_data(self):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Smruti@1234",
                database="hotelmanagementsystem"
            )
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM details")
            rows = cursor.fetchall()

            if len(rows) != 0:
                self.room_table.delete(*self.room_table.get_children())
                for row in rows:
                    self.room_table.insert("", END, values=row)

            conn.close()

        except Exception as e:
            messagebox.showerror("Error", f"Database error: {e}", parent=self.root)

    def reset_data(self):
        self.var_floor.set("")
        self.var_roomno.set("")
        self.var_roomtype.set("")


# ================== MAIN ==================
if __name__ == "__main__":
    root = Tk()
    obj = DetailsRoom(root)
    root.mainloop()