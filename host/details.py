from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector


class DetailsRoom:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x550+230+220")

        # ================= VARIABLES =================
        self.var_floor = StringVar()
        self.var_roomno = StringVar()
        self.var_roomtype = StringVar()

        # ================= TITLE =================
        Label(self.root, text="ROOM BOOKING DETAILS",
              font=("times new roman", 18, 'bold'),
              bg="black", fg="gold", bd=4, relief=RIDGE
              ).place(x=0, y=0, width=1295, height=50)

        # ================= LEFT FRAME =================
        frame = LabelFrame(self.root, text="Room Details",
                           font=("times new roman", 12, "bold"))
        frame.place(x=5, y=50, width=540, height=350)

        # Floor
        Label(frame, text="Floor").grid(row=0, column=0, padx=10, pady=5, sticky=W)
        ttk.Entry(frame, textvariable=self.var_floor).grid(row=0, column=1)

        # Room No
        Label(frame, text="Room No").grid(row=1, column=0, padx=10, pady=5, sticky=W)
        ttk.Entry(frame, textvariable=self.var_roomno).grid(row=1, column=1)

        # Room Type
        Label(frame, text="Room Type").grid(row=2, column=0, padx=10, pady=5, sticky=W)
        ttk.Entry(frame, textvariable=self.var_roomtype).grid(row=2, column=1)

        # ================= BUTTONS =================
        btn_frame = Frame(frame)
        btn_frame.place(x=0, y=200, width=500, height=40)

        Button(btn_frame, text="Add", command=self.add_data,
               bg="black", fg="gold", width=10).grid(row=0, column=0)

        Button(btn_frame, text="Update", command=self.update_data,
               bg="black", fg="gold", width=10).grid(row=0, column=1)

        Button(btn_frame, text="Delete", command=self.delete_data,
               bg="black", fg="gold", width=10).grid(row=0, column=2)

        Button(btn_frame, text="Reset", command=self.reset_data,
               bg="black", fg="gold", width=10).grid(row=0, column=3)

        # ================= TABLE =================
        table_frame = Frame(self.root)
        table_frame.place(x=600, y=55, width=600, height=360)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)

        self.room_table = ttk.Treeview(
            table_frame,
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

        self.room_table.pack(fill=BOTH, expand=1)

        # CLICK EVENT
        self.room_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_data()

    # ================= DB FUNCTIONS =================

    def connect_db(self):
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="Smruti@1234",
            database="hotelmanagementsystem"
        )

    def add_data(self):
        if self.var_floor.get() == "" or self.var_roomno.get() == "":
            messagebox.showerror("Error", "All fields required")
            return

        conn = self.connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO details VALUES (%s,%s,%s)",
            (self.var_floor.get(),
             self.var_roomno.get(),
             self.var_roomtype.get())
        )

        conn.commit()
        conn.close()

        self.fetch_data()
        self.reset_data()

    def fetch_data(self):
        conn = self.connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM details")
        rows = cursor.fetchall()
        

        self.room_table.delete(*self.room_table.get_children())
        for row in rows:
            self.room_table.insert("", END, values=row)

        conn.close()

    def get_cursor(self, event=""):
        cursor_row = self.room_table.focus()
        content = self.room_table.item(cursor_row)
        row = content["values"]

        if row:
            self.var_floor.set(row[0])
            self.var_roomno.set(row[1])
            self.var_roomtype.set(row[2])

    def update_data(self):
        if self.var_roomno.get() == "":
            messagebox.showerror("Error", "Select please enter mobile no",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Smruti@1234",database="hotelmanagementsystem")
            my_cursor=conn.cursor()

        
            my_cursor.execute(
            "UPDATE details SET floor=%s, roomtype=%s WHERE roomno=%s",
            (self.var_floor.get(),
             self.var_roomtype.get(),
             self.var_roomno.get())
        )

        conn.commit()
        conn.close()
        

        self.fetch_data()
        
        self.reset_data()

    def delete_data(self):
        if self.var_roomno.get() == "":
            messagebox.showerror("Error", "Select record first")
            return

        confirm = messagebox.askyesno("Delete", "Delete this record?")
        if confirm:
            conn = self.connect_db()
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM details WHERE roomno=%s",
                (self.var_roomno.get(),)
            )

            conn.commit()
            conn.close()

            self.fetch_data()
            self.reset_data()

    def reset_data(self):
        self.var_floor.set("")
        self.var_roomno.set("")
        self.var_roomtype.set("")


# ================= MAIN =================
if __name__ == "__main__":
    root = Tk()
    obj = DetailsRoom(root)
    root.mainloop()