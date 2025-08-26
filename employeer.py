
from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox, ttk
import sqlite3

class employeeClass:
    def __init__(self, root):
        self.root = root
        self.width = 1100
        self.height = 600
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (self.width // 2)
        y = (screen_height // 2) - (self.height // 2)
        self.root.geometry(f"{self.width}x{self.height}+{x}+{y}")
        self.root.title(" " * 80 + "Sistema de gerenciamento de caixa Atléticas UNI9")
        self.root.config(bg="#544a97")

        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()

        self.var_emp_id = StringVar()
        self.var_gender = StringVar()
        self.var_contact = StringVar()
        self.var_name = StringVar()
        self.var_dob = StringVar()
        self.var_doj = StringVar()
        self.var_email = StringVar()
        self.var_pass = StringVar()
        self.var_utype = StringVar()

        SearchFrame = LabelFrame(self.root, text="Pesquisar Usuários", font=("Andalus", 15), bg="white", fg="#544a97")
        SearchFrame.place(x=250, y=20, width=600, height=70)

        cmb_search = ttk.Combobox(SearchFrame, textvariable=self.var_searchby, values=("Select", "Email", "Name", "Contact"), state='readonly', justify=CENTER, font=("times new roman", 15))
        cmb_search.place(x=10, y=10, width=180)
        cmb_search.current(0)

        txt_search = Entry(SearchFrame, textvariable=self.var_searchtxt, font=("times new roman", 15), bg="#544a97", bd=3).place(x=200, y=10)
        btn_search = Button(SearchFrame, text="Pesquisar", font=("times new roman", 15), bg="#544a97", fg="Black", cursor="hand2").place(x=440, y=10, width=150, height=30)

        title = Label(self.root, text="Detalhes", font=("goudy old style", 15, "bold"), bg="#544a97", fg="white", bd=3).place(x=50, y=100, width=500)

        Label(self.root, text="Emp ID", font=("times new roman", 15, "bold"), bg="#544a97", fg="white").place(x=50, y=150)
        Label(self.root, text="Sexo", font=("times new roman", 15, "bold"), bg="#544a97", fg="white").place(x=370, y=150)
        Label(self.root, text="Contato", font=("times new roman", 15, "bold"), bg="#544a97", fg="white").place(x=750, y=150)

        Entry(self.root, textvariable=self.var_emp_id, font=("ARIEL", 14)).place(x=150, y=150, width=180)
        Entry(self.root, textvariable=self.var_gender, font=("ARIEL", 14)).place(x=450, y=150, width=180)
        Entry(self.root, textvariable=self.var_contact, font=("ARIEL", 14), bg="white").place(x=850, y=150, width=180)

        Label(self.root, text="Nome", font=("goudy old style", 15), bg="#544a97", fg="white").place(x=50, y=190)
        Label(self.root, text="D_nac", font=("goudy old style", 15), bg="#544a97", fg="white").place(x=370, y=190)
        Label(self.root, text="Data Contrato", font=("times new roman", 15), bg="#544a97", fg="white").place(x=750, y=190)

        Entry(self.root, textvariable=self.var_name, font=("ARIEL", 14), bg="white").place(x=150, y=190, width=180)
        Entry(self.root, textvariable=self.var_dob, font=("ARIEL", 14), bg="white").place(x=450, y=190, width=180)
        Entry(self.root, textvariable=self.var_doj, font=("ARIEL", 14), bg="white").place(x=850, y=190, width=180)

        Label(self.root, text="Email", font=("times new roman", 15), bg="#544a97", fg="white").place(x=50, y=230)
        Label(self.root, text="Senha", font=("times new roman", 15), bg="#544a97", fg="white").place(x=370, y=230)
        Label(self.root, text="Usuario", font=("times new roman", 15), bg="#544a97", fg="white").place(x=750, y=230)

        Entry(self.root, textvariable=self.var_email, font=("ARIEL", 14), bg="white").place(x=150, y=230, width=180)
        Entry(self.root, textvariable=self.var_pass, font=("ARIEL", 14), bg="white").place(x=450, y=230, width=180)

        cmb_utype = ttk.Combobox(self.root, textvariable=self.var_utype, values=("Admin", "Funcionario"), state='readonly', justify=CENTER, font=("goudy old style", 12))
        cmb_utype.place(x=850, y=230, width=180)
        cmb_utype.current(0)

        Label(self.root, text="Endereco", font=("goudy old style", 15), bg="#544a97", fg="white").place(x=50, y=270)
        self.txt_address = Text(self.root, font=("ARIEL", 14), bg="white")
        self.txt_address.place(x=150, y=280, width=300, height=60)

        Button(self.root, text="Salvar", font=("times new roman", 15), bg="#ECECEC", fg="Black", bd=0, cursor="hand2", command=self.add).place(x=500, y=330, width=110, height=28)

        emp_frame = Frame(self.root, bd=3, relief=RIDGE)
        emp_frame.place(x=0, y=380, relwidth=1, height=120)

        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)

        self.EmployeeTable = ttk.Treeview(emp_frame, columns=("eid", "name", "email", "gender", "contact", "dob", "doj", "pass", "utype", "address"), yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill="x")
        scrolly.pack(side=RIGHT, fill="y")
        scrollx.config(command=self.EmployeeTable.xview)
        scrolly.config(command=self.EmployeeTable.yview)

        for col in self.EmployeeTable["columns"]:
            self.EmployeeTable.heading(col, text=col.upper())
            self.EmployeeTable.column(col, width=100)
        self.EmployeeTable.column("address", width=200)

        self.EmployeeTable["show"] = "headings"
        self.EmployeeTable.pack(fill=BOTH, expand=1)
        self.EmployeeTable.bind("<ButtonRelease-1>", self.get_data)
        self.show()

    def add(self):
        con = sqlite3.connect(database=r'tbs.db')
        cur = con.cursor()
        try:
            if self.var_emp_id.get() == "":
                messagebox.showerror("Erro", "ID Necessaria", parent=self.root)
            else:
                cur.execute("SELECT * FROM employee WHERE eid=?", (self.var_emp_id.get(),))
                row = cur.fetchone()
                if row is not None:
                    messagebox.showerror("Erro", "ID ja atribuida, tente outro ID", parent=self.root)
                else:
                    cur.execute("INSERT INTO employee(eid, name, email, gender, contact, dob, doj, pass, utype, address) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (
                        self.var_emp_id.get(),
                        self.var_name.get(),
                        self.var_email.get(),
                        self.var_gender.get(),
                        self.var_contact.get(),
                        self.var_dob.get(),
                        self.var_doj.get(),
                        self.var_pass.get(),
                        self.var_utype.get(),
                        self.txt_address.get('1.0', END).strip()
                    ))
                    con.commit()
                    messagebox.showinfo("Sucesso", "Cadastro feito", parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Erro", f"Erro de: {str(ex)}", parent=self.root)

    def show(self):
        con = sqlite3.connect(database=r'tbs.db')
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM employee")
            rows = cur.fetchall()
            self.EmployeeTable.delete(*self.EmployeeTable.get_children())
            for row in rows:
                self.EmployeeTable.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Erro", f"De: {str(ex)}", parent=self.root)

    def get_data(self, ev):
        f = self.EmployeeTable.focus()
        content = (self.EmployeeTable.item(f))
        row = content['values']
        if row:
            self.var_emp_id.set(row[0])
            self.var_name.set(row[1])
            self.var_email.set(row[2])
            self.var_gender.set(row[3])
            self.var_contact.set(row[4])
            self.var_dob.set(row[5])
            self.var_doj.set(row[6])
            self.var_pass.set(row[7])
            self.var_utype.set(row[8])
            self.txt_address.delete('1.0', END)
            self.txt_address.insert(END, row[9])

if __name__ == "__main__":
    root = Tk()
    obj = employeeClass(root)
    root.mainloop()