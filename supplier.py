# from tkinter import *
# from PIL import ImageTk, Image
# from tkinter import messagebox, ttk
# import tkinter.ttk as ttk
# import sqlite3


# class supplierClass:
#     def __init__(self, root):
#         self.root = root
#         self.width = 1100
#         self.height = 600
#         screen_width = self.root.winfo_screenwidth()
#         screen_height = self.root.winfo_screenheight()
#         x = (screen_width // 2) - (self.width // 2)
#         y = (screen_height // 2) - (self.height // 2)
#         self.root.geometry(f"{self.width}x{self.height}+{x}+{y}")
#         self.root.title(" " * 80 + "Sistema de gerenciamento de caixa Atléticas UNI9")
#         self.root.config(bg="#544a97")  # Fundo roxo
#         self.root.focus_force()
        
        
#         self.var_searchby = StringVar()
#         self.var_searchtxt = StringVar()

#         self.var_sup_invoice = StringVar()
#         self.var_gender = StringVar()
#         self.var_contact = StringVar()
#         self.var_name = StringVar()
#         self.var_supdate = StringVar()

# # Pesquisa
#         lbl_search = Label(self.root, text="Numero Fiscal.", bg="white", font=("goudy old style", 12))
#         lbl_search.place(x=690, y=80)

#         txt_search = Entry(self.root, textvariable=self.var_searchtxt, font=("goudy old style", 15), bg="white", bd=1)
#         txt_search.place(x=810, y=80, width=180)

#         btn_search = Button(self.root, text="Pesquisar", font=("goudy old style", 15, "bold"),
#                             bg="#7272F3", fg="white", bd=3)
#         btn_search.place(x=1000, y=79, width=100, height=28)

#         # Título
#         title = Label(self.root, text="Detalhes do fornecedor", font=("goudy old style", 15, "bold"),
#                       bg="Teal", fg="white")
#         title.place(x=50, y=10, width=1000)

#         # Labels e Entradas
#         lbl_supplier_invoice = Label(self.root, text="Numero Fiscal.", font=("goudy old style", 14), bg="white")
#         lbl_supplier_invoice.place(x=50, y=80)
#         txt_supplier_invoice = Entry(self.root, textvariable=self.var_sup_invoice, font=("ARIEL", 14), bg="white")
#         txt_supplier_invoice.place(x=180, y=80, width=180)

#         lbl_name = Label(self.root, text="Nome", font=("goudy old style", 14), bg="white")
#         lbl_name.place(x=50, y=120)
#         txt_name = Entry(self.root, textvariable=self.var_name, font=("ARIEL", 14), bg="white")
#         txt_name.place(x=180, y=120, width=180)

#         lbl_contact = Label(self.root, text="Contato", font=("goudy old style", 14), bg="white")
#         lbl_contact.place(x=50, y=160)
#         txt_contact = Entry(self.root, textvariable=self.var_contact, font=("ARIEL", 14), bg="white")
#         txt_contact.place(x=180, y=160, width=180)

#         lbl_supdate = Label(self.root, text="Data", font=("goudy old style", 14), bg="white")
#         lbl_supdate.place(x=50, y=200)
#         var_supdate = Entry(self.root, textvariable=self.var_supdate, font=("ARIEL", 14), bg="white")
#         var_supdate.place(x=180, y=200, width=180)

#         # Botões
#         btn_add = Button(self.root, text="Salvar", font=("goudy old style", 15), bg="#7272F3", fg="white", cursor="hand2")
#         btn_add.place(x=400, y=300, width=110)

#         btn_update = Button(self.root, text="Atualizar", font=("goudy old style", 15), bg="#7272F3", fg="white", cursor="hand2")
#         btn_update.place(x=520, y=300, width=110)

#         btn_delete = Button(self.root, text="Deletar", font=("goudy old style", 15), bg="#7272F3", fg="white", cursor="hand2")
#         btn_delete.place(x=640, y=300, width=110)

#         btn_clear = Button(self.root, text="Limpar", font=("goudy old style", 15), bg="#7272F3", fg="white", cursor="hand2")
#         btn_clear.place(x=760, y=300, width=110)

#         # Tabela de Fornecedores
#         emp_frame = Frame(self.root, bd=3, relief=RIDGE)
#         emp_frame.place(x=700, y=120, width=380, height=350)

#         scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)
#         scrolly = Scrollbar(emp_frame, orient=VERTICAL)

#         self.supplierTable = ttk.Treeview(emp_frame,
#                                           columns=("invoice", "name", "contact", "supdate"),
#                                           yscrollcommand=scrolly.set,
#                                           xscrollcommand=scrollx.set)

#         scrollx.pack(side=BOTTOM, fill=X)
#         scrolly.pack(side=RIGHT, fill=Y)
#         scrollx.config(command=self.supplierTable.xview)
#         scrolly.config(command=self.supplierTable.yview)

#         self.supplierTable.heading("invoice", text="Nota.")
#         self.supplierTable.heading("name", text="Nome")
#         self.supplierTable.heading("contact", text="Contato")
#         self.supplierTable.heading("supdate", text="Data")
#         self.supplierTable["show"] = "headings"

#         self.supplierTable.column("invoice", width=90)
#         self.supplierTable.column("name", width=100)
#         self.supplierTable.column("contact", width=100)
#         self.supplierTable.column("supdate", width=100)

#         self.supplierTable.pack(fill=BOTH, expand=1)
#         self.supplierTable.bind("<ButtonRelease-1>", self.get_data)

#     def add(self):
#         con = sqlite3.connect(database='tbs.db')
#         cur = con.cursor()
#         try:
#             if self.var_sup_invoice.get() == "":
#                 messagebox.showerror("Error", "Notas obrigatório", parent=self.root)
#             else:
#                 cur.execute("SELECT * FROM supplier WHERE invoice=?", (self.var_sup_invoice.get(),))
#                 row = cur.fetchone()
#                 if row is not None:
#                     messagebox.showerror("Error", "ESTA NOTA JÁ EXISTE NO NOSSO BANCO DE DADOS COM ESTE ID, TENTE UM ID DIFERENTE", parent=self.root)
#                 else:
#                     cur.execute(
#                         "INSERT INTO supplier(invoice, name, contact, supdate) VALUES (?, ?, ?, ?)",
#                         (
#                             self.var_sup_invoice.get(),
#                             self.var_name.get(),
#                             self.var_contact.get(),
#                             self.var_supdate.get()
#                         )
#                     )
#                     con.commit()
#                     messagebox.showinfo("Success", "FORNECEDOR CADASTRADO COM SUCESSO", parent=self.root)
#                     self.show()
#         except Exception as ex:
#             messagebox.showerror("Error", f"OCORREU UM ERRO DE : {str(ex)}", parent=self.root)

#     def show(self):
#         con = sqlite3.connect(database='tbs.db')
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT * FROM supplier")
#             rows = cur.fetchall()
#             self.supplierTable.delete(*self.supplierTable.get_children())
#             for row in rows:
#                 self.supplierTable.insert('', END, values=row)
#         except Exception as ex:
#             messagebox.showerror("Error", f"Erro de : {str(ex)}", parent=self.root)

#     def get_data(self, ev):
#         f = self.supplierTable.focus()
#         content = self.supplierTable.item(f)
#         row = content['values']
#         self.var_sup_invoice.set(row[0])
#         self.var_name.set(row[1])
#         self.var_contact.set(row[2])
#         self.var_supdate.set(row[3])

    
#     def update(self):
#         con = sqlite3.connect(database='tbs.db')
#         cur = con.cursor()
#         try:
#             if self.var_sup_invoice.get() == "":
#                 messagebox.showerror("Error", "Invoice No. required", parent=self.root)
#             else:
#                 cur.execute("Select * from supplier where invoice=?", (self.var_sup_invoice.get(),))
#                 row = cur.fetchone()
#                 if row is None:
#                     messagebox.showerror("Error", "Invalid Invoice No.", parent=self.root)
#                 else:
#                     cur.execute("Update supplier set name=?, contact=?, supdate=? where invoice=?", (
#                         self.var_name.get(),
#                         self.var_contact.get(),
#                         self.var_supdate.get(),
#                         self.var_sup_invoice.get()
#                     ))
#                     con.commit()
#                     messagebox.showinfo("Success", "Supplier Updated Successfully", parent=self.root)
#                     self.show()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)

#     def search(self):
#         if self.var_searchtxt.get() == "":
#             messagebox.showerror("Error", "Número da fatura deve ser exigido", parent=self.root)
#         else:
#             try:
#                 cur.execute("select * from supplier where invoice=?", (self.var_searchtxt.get(),))
#                 row = cur.fetchone()
#                 if row is None:
#                     messagebox.showerror("Error", "Nenhum registro encontrado!!!", parent=self.root)
#                 else:
#                     self.supplierTable.delete(*self.supplierTable.get_children())
#                     self.supplierTable.insert('', END, values=row)
#             except Exception as ex:
#                 messagebox.showerror("Error", f"Erro devido a: {str(ex)}", parent=self.root)

    
# if __name__ == "__main__":
#     root = Tk()
#     obj = supplierClass(root)
#     root.mainloop()


from tkinter import *
from tkinter import messagebox, ttk
from PIL import ImageTk, Image
import sqlite3


class supplierClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gerenciamento de Caixa Atléticas UNI9")
        self.root.config(bg="#544a97")

        self.width = 1100
        self.height = 600
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (self.width // 2)
        y = (screen_height // 2) - (self.height // 2)
        self.root.geometry(f"{self.width}x{self.height}+{x}+{y}")

        # Variáveis
        self.var_searchtxt = StringVar()
        self.var_sup_invoice = StringVar()
        self.var_name = StringVar()
        self.var_contact = StringVar()
        self.var_supdate = StringVar()

        self.setup_ui()
        self.show()

    def setup_ui(self):
        # Título
        Label(self.root, text="Detalhes do fornecedor", font=("goudy old style", 15, "bold"), bg="Teal", fg="white").place(x=50, y=10, width=1000)

        # Campos de entrada
        fields = [
            ("Numero Fiscal.", self.var_sup_invoice, 80),
            ("Nome", self.var_name, 120),
            ("Contato", self.var_contact, 160),
            ("Data", self.var_supdate, 200)
        ]
        for label, var, y in fields:
            Label(self.root, text=label, font=("goudy old style", 14), bg="white").place(x=50, y=y)
            Entry(self.root, textvariable=var, font=("ARIEL", 14), bg="white").place(x=180, y=y, width=180)

        # Pesquisa
        Label(self.root, text="Numero Fiscal.", bg="white", font=("goudy old style", 12)).place(x=690, y=80)
        Entry(self.root, textvariable=self.var_searchtxt, font=("goudy old style", 15), bg="white", bd=1).place(x=810, y=80, width=180)
        Button(self.root, text="Pesquisar", font=("goudy old style", 15, "bold"), bg="#7272F3", fg="white", bd=3, command=self.search).place(x=1000, y=79, width=100, height=28)

        # Botões de ação
        actions = [
            ("Salvar", self.add),
            ("Atualizar", self.update),
            ("Deletar", self.delete),
            ("Limpar", self.clear)
        ]
        for i, (text, cmd) in enumerate(actions):
            Button(self.root, text=text, font=("goudy old style", 15), bg="#7272F3", fg="white", cursor="hand2", command=cmd).place(x=100 + 120 * i, y=300, width=110)

        # Tabela
        emp_frame = Frame(self.root, bd=3, relief=RIDGE)
        emp_frame.place(x=700, y=120, width=380, height=350)

        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)
        scrolly = Scrollbar(emp_frame, orient=VERTICAL)

        self.supplierTable = ttk.Treeview(emp_frame, columns=("invoice", "name", "contact", "supdate"),
                                          yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.supplierTable.xview)
        scrolly.config(command=self.supplierTable.yview)

        for col, text in zip(("invoice", "name", "contact", "supdate"), ("Nota.", "Nome", "Contato", "Data")):
            self.supplierTable.heading(col, text=text)
            self.supplierTable.column(col, width=100)

        self.supplierTable["show"] = "headings"
        self.supplierTable.pack(fill=BOTH, expand=1)
        self.supplierTable.bind("<ButtonRelease-1>", self.get_data)

    def add(self):
        try:
            con = sqlite3.connect(database='tbs.db')
            cur = con.cursor()
            if self.var_sup_invoice.get() == "":
                messagebox.showerror("Error", "Notas obrigatório", parent=self.root)
            else:
                cur.execute("SELECT * FROM supplier WHERE invoice=?", (self.var_sup_invoice.get(),))
                if cur.fetchone() is not None:
                    messagebox.showerror("Error", "Nota já existe", parent=self.root)
                else:
                    cur.execute("INSERT INTO supplier(invoice, name, contact, supdate) VALUES (?, ?, ?, ?)",
                                (self.var_sup_invoice.get(), self.var_name.get(), self.var_contact.get(), self.var_supdate.get()))
                    con.commit()
                    messagebox.showinfo("Success", "Fornecedor cadastrado com sucesso", parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Erro: {str(ex)}", parent=self.root)

    def show(self):
        try:
            con = sqlite3.connect(database='tbs.db')
            cur = con.cursor()
            cur.execute("SELECT * FROM supplier")
            rows = cur.fetchall()
            self.supplierTable.delete(*self.supplierTable.get_children())
            for row in rows:
                self.supplierTable.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Erro: {str(ex)}", parent=self.root)

    def get_data(self, ev):
        f = self.supplierTable.focus()
        content = self.supplierTable.item(f)
        row = content['values']
        if row:
            self.var_sup_invoice.set(row[0])
            self.var_name.set(row[1])
            self.var_contact.set(row[2])
            self.var_supdate.set(row[3])

    def update(self):
        try:
            con = sqlite3.connect(database='tbs.db')
            cur = con.cursor()
            if self.var_sup_invoice.get() == "":
                messagebox.showerror("Error", "Nota obrigatória", parent=self.root)
            else:
                cur.execute("SELECT * FROM supplier WHERE invoice=?", (self.var_sup_invoice.get(),))
                if cur.fetchone() is None:
                    messagebox.showerror("Error", "Nota inválida", parent=self.root)
                else:
                    cur.execute("UPDATE supplier SET name=?, contact=?, supdate=? WHERE invoice=?",
                                (self.var_name.get(), self.var_contact.get(), self.var_supdate.get(), self.var_sup_invoice.get()))
                    con.commit()
                    messagebox.showinfo("Success", "Fornecedor atualizado com sucesso", parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Erro: {str(ex)}", parent=self.root)

    def delete(self):
        try:
            con = sqlite3.connect(database='tbs.db')
            cur = con.cursor()
            if self.var_sup_invoice.get() == "":
                messagebox.showerror("Error", "Nota obrigatória", parent=self.root)
            else:
                cur.execute("DELETE FROM supplier WHERE invoice=?", (self.var_sup_invoice.get(),))
                con.commit()
                messagebox.showinfo("Success", "Fornecedor deletado com sucesso", parent=self.root)
                self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Erro: {str(ex)}", parent=self.root)

    def search(self):
        try:
            con = sqlite3.connect(database='tbs.db')
            cur = con.cursor()
            if self.var_searchtxt.get() == "":
                messagebox.showerror("Error", "Número da fatura deve ser exigido", parent=self.root)
            else:
                cur.execute("SELECT * FROM supplier WHERE invoice=?", (self.var_searchtxt.get(),))
                row = cur.fetchone()
                if row:
                    self.supplierTable.delete(*self.supplierTable.get_children())
                    self.supplierTable.insert('', END, values=row)
                else:
                    messagebox.showerror("Error", "Nenhum registro encontrado!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Erro: {str(ex)}", parent=self.root)

    def clear(self):
        self.var_sup_invoice.set("")
        self.var_name.set("")
        self.var_contact.set("")
        self.var_supdate.set("")
        self.var_searchtxt.set("")
        self.show()


if __name__ == "__main__":
    root = Tk()
    app = supplierClass(root)
    root.mainloop()