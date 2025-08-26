# from tkinter import *
# from PIL import ImageTk, Image
# from tkinter import messagebox, ttk
# import tkinter.ttk as ttk
# import sqlite3


# def add_placeholder(entry,placeholder_text):
#     def on_focus_in(event):
#         if entry.get() == placeholder_text:
#             entry.delete(0,"end")
#             entry.config(fg="black")
    
#     def on_focus_out(event):
#         if not entry.get():
#             entry.insert(0,placeholder_text)
#             entry.config(fg="grey")
    
#     entry.insert(0,placeholder_text)
#     entry.config(fg="grey")
    
#     entry.bind("<FocusIn>", on_focus_in)
#     entry.bind("<FocusOut>",on_focus_out)
    
# class stockClass:
#     def __init__(self,root):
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
        
#         self.var_searchby = StringVar()
#         self.var_searchtxt = StringVar()

#         self.var_pid = StringVar()
#         self.var_hsncode = StringVar()
#         self.var_discount = StringVar()
#         self.sup_list =[]
#         self.var_sup = StringVar()
        
#         self.var_name = StringVar()
#         self.var_price = StringVar()
#         self.var_qty= StringVar()
        
#         stock_Frame=Frame(self.root,bd=3, relief=RIDGE, bg="white")
#         stock_Frame.place(x=10,y=10,width=450,height=480)
        
#         title = Label(stock_Frame, text="Detalhes do estoque", font=("goudy old style", 18, "bold"), bg="Teal", fg="white", bd=2)
#         title.pack(side=TOP, fill=X)

#         lbl_pid = Label(stock_Frame, text="ID", font=("goudy old style", 15, "bold"), bg="white", bd=3).place(x=30, y=60)
#         lbl_supplier = Label(stock_Frame, text="Fornecedor", font=("goudy old style", 15, "bold"), bg="white", bd=3).place(x=30, y=120)
#         lbl_item_name = Label(stock_Frame, text="Produto", font=("goudy old style", 15, "bold"), bg="white", bd=3).place(x=30, y=180)
#         lbl_hsn_code = Label(stock_Frame, text="HSN", font=("goudy old style", 15, "bold"), bg="white", bd=3).place(x=30, y=240)
#         lbl_price = Label(stock_Frame, text="Preço", font=("goudy old style", 15, "bold"), bg="white", bd=3).place(x=30, y=300)
#         lbl_qty = Label(stock_Frame, text="Qtde.", font=("goudy old style", 15, "bold"), bg="white", bd=3).place(x=30, y=360)
#         lbl_discount = Label(stock_Frame, text="Desconto", font=("goudy old style", 15, "bold"), bg="white", bd=3).place(x=30, y=420)

#         txt_pid = Entry(stock_Frame, textvariable=self.var_pid, font=("goudy old style", 12), bg="white").place(x=150, y=60)
#         txt_name = Entry(stock_Frame, textvariable=self.var_name, font=("goudy old style", 12), bg="white").place(x=150, y=120)

#         var_hsncode = StringVar()
#         txt_hsn_code = Entry(stock_Frame, textvariable=var_hsncode, font=("goudy old style", 12), bg="white")
#         txt_hsn_code.place(x=150, y=210, width=280)
#         add_placeholder(txt_hsn_code, "Nomenclatura do Sistema Harmonizado")

#         txt_price = Entry(stock_Frame, textvariable=self.var_price, font=("goudy old style", 12), bg="white").place(x=150, y=260)
#         txt_qty = Entry(stock_Frame, textvariable=self.var_qty, font=("goudy old style", 12), bg="white").place(x=150, y=320)
#         txt_discount = Entry(stock_Frame, textvariable=self.var_discount, font=("goudy old style", 12), bg="white").place(x=150, y=380)

#         btn_add = Button(stock_Frame, text="Salvar", font=("goudy old style", 15), bg="Olive", fg="white", bd=0, cursor="hand2")
#         btn_update = Button(stock_Frame, text="Atualizar", font=("goudy old style", 15), bg="Olive", fg="white", bd=0, cursor="hand2")
#         btn_delete = Button(stock_Frame, text="Deletar", font=("goudy old style", 15), bg="Olive", fg="white", bd=0, cursor="hand2")
#         btn_clear = Button(stock_Frame, text="Limpar", font=("goudy old style", 15), bg="Olive", fg="white", bd=0, cursor="hand2")

#         SearchFrame = LabelFrame(self.root, text="Pesquisar Funcionario", font=("goudy old style", 12), bg="Teal", bd=3, relief=GROOVE)
#         SearchFrame.place(x=480, y=10, width=600, height=80)

#         cmb_search = ttk.Combobox(SearchFrame, textvariable=self.var_searchby, values=("Select", "Supplier", "Itemname"), state='readonly', justify=LEFT, font=("goudy old style", 12))
#         cmb_search.place(x=10, y=10, width=180)
#         cmb_search.current(0)

#         # Alterando os valores no ComboBox
#         cmb_search = ttk.Combobox(
#             SearchFrame,
#             textvariable=self.var_searchby,
#             values=("Selecione", "Fornecedor", "Prod_Nome"),
#             state='readonly',
#             justify=CENTER,
#             font=("goudy old style", 12)
#         )
#         cmb_search.place(x=10, y=10, width=180)
#         cmb_search.current(0)

#         # Mapeando valores do ComboBox para nomes das colunas do banco de dados
#         self.search_map = {
#             "Fornecedor": "supplier",
#             "Prod_Nome": "itemname"
#         }

#         txt_search = Entry(SearchFrame, textvariable=self.var_searchtxt, font=("goudy old style", 15), bg="white", bd=1)
#         txt_search.place(x=200, y=10)

#         btn_search = Button(SearchFrame, text="Pesquisar", font=("goudy old style", 15, "bold"), bg="black", fg="white", bd=0)
#         btn_search.place(x=410, y=9, width=150, height=30)

#         s_Frame = Frame(self.root, bd=3, relief=RIDGE)
#         s_Frame.place(x=480, y=100, width=600, height=390)

#         scrolly = Scrollbar(s_Frame, orient=VERTICAL)
#         scrollx = Scrollbar(s_Frame, orient=HORIZONTAL)

#         self.StockTable = ttk.Treeview(s_Frame, columns=("pid", "Supplier", "itemname", "hsncode", "price", "qty", "discount"))

#         scrolly.pack(side=RIGHT, fill=Y)
#         scrollx.pack(side=BOTTOM, fill=X)

#         scrollx.config(command=self.StockTable.xview)
#         scrolly.config(command=self.StockTable.yview)

#         self.StockTable.config(xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)

#         self.StockTable.heading("pid", text="ID")
#         self.StockTable.heading("Supplier", text="Fornecedor")
#         self.StockTable.heading("itemname", text="Nome Prod")
#         self.StockTable.heading("hsncode", text="HSN")
#         self.StockTable.heading("price", text="Preço")
#         self.StockTable.heading("qty", text="Quantidade")
#         self.StockTable.heading("discount", text="Desconto")

#         self.StockTable["show"] = "headings"
#         self.StockTable.column("pid", width=90)
#         self.StockTable.column("Supplier", width=100)
#         self.StockTable.column("itemname", width=100)
#         self.StockTable.column("hsncode", width=100)
#         self.StockTable.column("price", width=100)
#         self.StockTable.column("qty", width=100)
#         self.StockTable.column("discount", width=100)
#         self.StockTable.pack(fill=BOTH, expand=1)
#         self.StockTable.bind("<ButtonRelease-1>")
#         self.show()
#         self.fetch_sup()
        
#     def fetch_sup(self):
#         con = sqlite3.connect(database='tbs.db')
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT name FROM supplier")
#             sup = cur.fetchall()
#             self.sup_list.append("Empty")
#             if len(sup) > 0:
#                 del self.sup_list[:]
#                 self.sup_list.append("Select")
#                 for i in sup:
#                     self.sup_list.append(i[0])
#         except Exception as ex:
#             messagebox.showerror("Erro", f"Erro devido a: {str(ex)}", parent=self.root)


#     def add(self):
#         con = sqlite3.connect(database='tbs.db')
#         cur = con.cursor()
#         try:
#             if self.var_sup.get() == "Select" or self.var_name.get() == "":
#                 messagebox.showerror("Erro", "Todos os campos são obrigatórios", parent=self.root)
#             else:
#                 cur.execute("SELECT * FROM stock WHERE itemname=?", (self.var_name.get(),))
#                 row = cur.fetchone()
#                 if row is not None:
#                     messagebox.showerror("Erro", "Produto já presente, tente diferente", parent=self.root)
#                 else:
#                     cur.execute("""
#                         INSERT INTO stock (supplier, itemname, hsncode, price, qty, discount)
#                         VALUES (?, ?, ?, ?, ?, ?)
#                     """, (
#                         self.var_sup.get(),
#                         self.var_name.get(),
#                         self.var_hsncode.get(),
#                         self.var_price.get(),
#                         self.var_qty.get(),
#                         self.var_discount.get()
#                     ))
#                     con.commit()
#                     messagebox.showinfo("Sucesso", "Item adicionado com sucesso", parent=self.root)
#                     self.show()
#         except Exception as ex:
#             messagebox.showerror("Erro", f"Erro devido a: {str(ex)}", parent=self.root)

#     def clear(self):
#         self.var_sup_invoice.set("")
#         self.var_name.set("")
#         self.var_contact.set("")
#         self.var_supdate.set("")
#         self.var_searchtxt.set("")
#         self.show()


# if __name__ == "__main__":
#     root = Tk()
#     obj = stockClass(root)
#     root.mainloop()


from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox, ttk
import sqlite3


def add_placeholder(entry, placeholder_text):
    def on_focus_in(event):
        if entry.get() == placeholder_text:
            entry.delete(0, "end")
            entry.config(fg="black")

    def on_focus_out(event):
        if not entry.get():
            entry.insert(0, placeholder_text)
            entry.config(fg="grey")

    entry.insert(0, placeholder_text)
    entry.config(fg="grey")
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)


class stockClass:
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

        self.var_pid = StringVar()
        self.var_hsncode = StringVar()
        self.var_discount = StringVar()
        self.sup_list = []
        self.var_sup = StringVar()
        self.var_name = StringVar()
        self.var_price = StringVar()
        self.var_qty = StringVar()

        stock_Frame = Frame(self.root, bd=3, relief=RIDGE, bg="white")
        stock_Frame.place(x=10, y=10, width=450, height=480)

        title = Label(stock_Frame, text="Detalhes do estoque", font=("goudy old style", 18, "bold"), bg="Teal", fg="white", bd=2)
        title.pack(side=TOP, fill=X)

        Label(stock_Frame, text="ID", font=("goudy old style", 15, "bold"), bg="white").place(x=30, y=60)
        Label(stock_Frame, text="Fornecedor", font=("goudy old style", 15, "bold"), bg="white").place(x=30, y=120)
        Label(stock_Frame, text="Produto", font=("goudy old style", 15, "bold"), bg="white").place(x=30, y=180)
        Label(stock_Frame, text="HSN", font=("goudy old style", 15, "bold"), bg="white").place(x=30, y=240)
        Label(stock_Frame, text="Preço", font=("goudy old style", 15, "bold"), bg="white").place(x=30, y=300)
        Label(stock_Frame, text="Qtde.", font=("goudy old style", 15, "bold"), bg="white").place(x=30, y=360)
        Label(stock_Frame, text="Desconto", font=("goudy old style", 15, "bold"), bg="white").place(x=30, y=420)

        Entry(stock_Frame, textvariable=self.var_pid, font=("goudy old style", 12), bg="white").place(x=150, y=60)
        Entry(stock_Frame, textvariable=self.var_sup, font=("goudy old style", 12), bg="white").place(x=150, y=120)
        Entry(stock_Frame, textvariable=self.var_name, font=("goudy old style", 12), bg="white").place(x=150, y=180)

        txt_hsn_code = Entry(stock_Frame, textvariable=self.var_hsncode, font=("goudy old style", 12), bg="white")
        txt_hsn_code.place(x=150, y=240)
        add_placeholder(txt_hsn_code, "Nomenclatura do Sistema Harmonizado")

        Entry(stock_Frame, textvariable=self.var_price, font=("goudy old style", 12), bg="white").place(x=150, y=300)
        Entry(stock_Frame, textvariable=self.var_qty, font=("goudy old style", 12), bg="white").place(x=150, y=360)
        Entry(stock_Frame, textvariable=self.var_discount, font=("goudy old style", 12), bg="white").place(x=150, y=420)

        Button(stock_Frame, text="Salvar", font=("goudy old style", 15), bg="Olive", fg="white", bd=0, command=self.add).place(x=10, y=450, width=100)
        Button(stock_Frame, text="Atualizar", font=("goudy old style", 15), bg="Olive", fg="white", bd=0).place(x=120, y=450, width=100)
        Button(stock_Frame, text="Deletar", font=("goudy old style", 15), bg="Olive", fg="white", bd=0).place(x=230, y=450, width=100)
        Button(stock_Frame, text="Limpar", font=("goudy old style", 15), bg="Olive", fg="white", bd=0, command=self.clear).place(x=340, y=450, width=100)

        SearchFrame = LabelFrame(self.root, text="Pesquisar Produto", font=("goudy old style", 12), bg="Teal", bd=3, relief=GROOVE)
        SearchFrame.place(x=480, y=10, width=600, height=80)

        self.search_map = {"Fornecedor": "supplier", "Prod_Nome": "itemname"}
        cmb_search = ttk.Combobox(SearchFrame, textvariable=self.var_searchby, values=("Selecione", "Fornecedor", "Prod_Nome"), state='readonly', justify=CENTER, font=("goudy old style", 12))
        cmb_search.place(x=10, y=10, width=180)
        cmb_search.current(0)

        Entry(SearchFrame, textvariable=self.var_searchtxt, font=("goudy old style", 15), bg="white").place(x=200, y=10)
        Button(SearchFrame, text="Pesquisar", font=("goudy old style", 15, "bold"), bg="black", fg="white", bd=0).place(x=410, y=9, width=150, height=30)

        s_Frame = Frame(self.root, bd=3, relief=RIDGE)
        s_Frame.place(x=480, y=100, width=600, height=390)

        scrolly = Scrollbar(s_Frame, orient=VERTICAL)
        scrollx = Scrollbar(s_Frame, orient=HORIZONTAL)

        self.StockTable = ttk.Treeview(s_Frame, columns=("pid", "Supplier", "itemname", "hsncode", "price", "qty", "discount"))
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.pack(side=BOTTOM, fill=X)

        self.StockTable.config(yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.config(command=self.StockTable.xview)
        scrolly.config(command=self.StockTable.yview)

        for col in self.StockTable["columns"]:
            self.StockTable.heading(col, text=col.title())
            self.StockTable.column(col, width=100)
        self.StockTable["show"] = "headings"
        self.StockTable.pack(fill=BOTH, expand=1)

        self.show()
        self.fetch_sup()

    def fetch_sup(self):
        con = sqlite3.connect(database='tbs.db')
        cur = con.cursor()
        try:
            cur.execute("SELECT name FROM supplier")
            sup = cur.fetchall()
            self.sup_list.clear()
            self.sup_list.append("Select")
            for i in sup:
                self.sup_list.append(i[0])
        except Exception as ex:
            messagebox.showerror("Erro", f"Erro devido a: {str(ex)}", parent=self.root)

    def add(self):
        con = sqlite3.connect(database='tbs.db')
        cur = con.cursor()
        try:
            if self.var_sup.get() == "Select" or self.var_name.get() == "":
                messagebox.showerror("Erro", "Todos os campos são obrigatórios", parent=self.root)
            else:
                cur.execute("SELECT * FROM stock WHERE itemname=?", (self.var_name.get(),))
                row = cur.fetchone()
                if row is not None:
                    messagebox.showerror("Erro", "Produto já presente, tente diferente", parent=self.root)
                else:
                    cur.execute("""INSERT INTO stock (supplier, itemname, hsncode, price, qty, discount) VALUES (?, ?, ?, ?, ?, ?)""", (
                        self.var_sup.get(),
                        self.var_name.get(),
                        self.var_hsncode.get(),
                        self.var_price.get(),
                        self.var_qty.get(),
                        self.var_discount.get()
                    ))
                    con.commit()
                    messagebox.showinfo("Sucesso", "Item adicionado com sucesso", parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Erro", f"Erro devido a: {str(ex)}", parent=self.root)

    def clear(self):
        self.var_sup.set("Select")
        self.var_name.set("")
        self.var_hsncode.set("")
        self.var_price.set("")
        self.var_qty.set("")
        self.var_discount.set("")
        self.var_searchtxt.set("")
        self.show()

    def show(self):
        pass  # Preencha com o código para listar os produtos na tabela


if __name__ == "__main__":
    root = Tk()
    obj = stockClass(root)
    root.mainloop()
