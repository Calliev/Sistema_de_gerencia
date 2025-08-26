# from tkinter import *
# from PIL import ImageTk, Image
# # from employee import employeeClass
# # from supplier import supplierClass
# # from stock import stockClass
# # from sales import salesClass
# from billing import billClass
# from tkinter import messagebox
# import sqlite3
# import time
# import os


# class TBS:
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

#         title = Label(self.root, text="Ferramentas", font=("goudy old style", 15, "bold"), bg="#544a97", fg="white", bd=3).place(x=50, y=100, width=500)

        
#         btn_employee = Button(LeftMenu, text="Usuário", image=self.icon_side, compound=LEFT, padx=20, anchor="w")
#         btn_supplier = Button(LeftMenu, text="Fornecedor", image=self.icon_side, compound=LEFT, padx=20, anchor="w")
#         btn_stock = Button(LeftMenu, text="Estoque", image=self.icon_side, compound=LEFT, padx=20, anchor="w")
#         btn_sales = Button(LeftMenu, text="Vendas", image=self.icon_side, compound=LEFT, padx=20, anchor="w")
#         btn_billing = Button(LeftMenu, text="Cobrança", image=self.icon_side, compound=LEFT, padx=20, anchor="w")





# if __name__=="__main__":
#     root = Tk()
#     obj = TBS(root)
#     root.mainloop()

from tkinter import *
from PIL import ImageTk, Image
from employeer import employeeClass
from supplier import supplierClass
from stock import stockClass
from sales import salesClass
from billing import billClass

class TBS:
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
        self.root.config(bg="#544a97")  # Fundo roxo

        title = Label(self.root, text="Ferramentas", font=("goudy old style", 20, "bold"), bg="#544a97", fg="white")
        title.pack(pady=30)

        # Ícone de botão fictício só para visual
        self.icon_side = PhotoImage(width=1, height=1)  # Imagem vazia (se tiver ícones, troque aqui)

        # Centralizando botões na tela
        btn_frame = Frame(self.root, bg="#544a97")
        btn_frame.pack(expand=True)

        Button(btn_frame, text="Usuário", image=self.icon_side, compound=LEFT, padx=20, width=200,
               font=("goudy old style", 14), anchor="w", command=self.employee).grid(row=0, column=0, pady=10, padx=20)
        Button(btn_frame, text="Fornecedor", image=self.icon_side, compound=LEFT, padx=20, width=200,
               font=("goudy old style", 14), anchor="w", command=self.supplier).grid(row=1, column=0, pady=10, padx=20)
        Button(btn_frame, text="Estoque", image=self.icon_side, compound=LEFT, padx=20, width=200,
               font=("goudy old style", 14), anchor="w", command=self.stock).grid(row=2, column=0, pady=10, padx=20)
        Button(btn_frame, text="Vendas", image=self.icon_side, compound=LEFT, padx=20, width=200,
               font=("goudy old style", 14), anchor="w", command=self.sales).grid(row=3, column=0, pady=10, padx=20)
        Button(btn_frame, text="Cobrança", image=self.icon_side, compound=LEFT, padx=20, width=200,
               font=("goudy old style", 14), anchor="w", command=self.billing).grid(row=4, column=0, pady=10, padx=20)

    # Funções de chamada de janelas
    def employee(self):
        self.new_win = Toplevel(self.root)
        self.ne_obj = employeeClass(self.new_win)

    def supplier(self):
        self.new_win = Toplevel(self.root)
        self.ne_obj = supplierClass(self.new_win)

    def stock(self):
        self.new_win = Toplevel(self.root)
        self.ne_obj = stockClass(self.new_win)

    def sales(self):
        self.new_win = Toplevel(self.root)
        self.ne_obj = salesClass(self.new_win)

    def billing(self):
        self.new_win = Toplevel(self.root)
        self.ne_obj = billClass(self.new_win)


if __name__ == "__main__":
    root = Tk()
    obj = TBS(root)
    root.mainloop()
