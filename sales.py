from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
import os

class salesClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1190x500+220+130")
        blank_space = " "
        self.root.title(110 * blank_space + "Sistema de faturamento e gerenciamento de faturas | Desenvolvido por Curso")
        self.root.config(bg="white")
        self.root.focus_force()
        self.root.config(bg="#F5F5F5")

        self.bill_list = []
        self.var_invoice = StringVar()

        lbl_title = Label(self.root, text="Ver contas de clientes", font=("goudy old style", 16, "bold"), bg="#F5F5F5", fg="black")
        lbl_title.pack(side=TOP, fill=X, padx=10, pady=20)

        lbl_invoice = Label(self.root, text="Numero Nota.", font=("goudy old style", 12), bg="#F5F5F5")
        lbl_invoice.place(x=50, y=100)

        txt_invoice = Entry(self.root, textvariable=self.var_invoice, font=("goudy old style", 15), bg="white")
        txt_invoice.place(x=160, y=100)

        btn_search = Button(self.root, text="Pesquisar", font=("goudy old style", 15, "bold"), bg="#722F37", fg="white", cursor="hand2")
        btn_clear = Button(self.root, text="Limpar", font=("goudy old style", 15, "bold"), bg="#722F37", fg="white", cursor="hand2")

        sales_frame = Frame(self.root, bd=3, relief=RIDGE)
        sales_frame.place(x=50, y=140, width=600, height=300)

        scrolly = Scrollbar(sales_frame, orient=VERTICAL)
        self.sales_list = Listbox(sales_frame, font=("goudy old style", 15), bg="white", yscrollcommand=scrolly.set)
        scrolly.pack(side=RIGHT, fill=Y)
        scrolly.config(command=self.sales_list.yview)
        self.sales_list.pack(fill=BOTH, expand=True)
        self.sales_list.bind("<ButtonRelease-1>")

        bill_frame = Frame(self.root, bd=3, relief=RIDGE)
        bill_frame.place(x=280, y=140, width=600, height=300)

        lbl_title = Label(bill_frame, text="Área de fatura do cliente", font=("goudy old style", 20), bg="#722F37", fg="white")
        lbl_title.pack(side=TOP, fill=X)

        scrolly2 = Scrollbar(bill_frame, orient=VERTICAL)
        self.bill_area = Text(bill_frame, yscrollcommand=scrolly2.set)
        scrolly2.pack(side=RIGHT, fill=Y)
        scrolly2.config(command=self.bill_area.yview)
        self.bill_area.pack(fill=BOTH, expand=1)
        
        self.show()
        
    def clear(self):
        self.show()
        self.bill_area.delete('1.0', END)

    def search(self):
        if self.var_invoice.get() == "":
            messagebox.showerror("Erro", "Número da fatura deve ser exigido", parent=self.root)
        else:
            if self.var_invoice.get() in self.bill_list:
                fp = open(f'bill/{self.var_invoice.get()}.txt', 'r')
                self.bill_area.delete('1.0', END)
                for i in fp:
                    self.bill_area.insert(END, i)
                fp.close()
            else:
                messagebox.showerror("Erro", "Número da fatura inválido.", parent=self.root)

    def show(self):
        del self.bill_list[:]
        self.sales_list.delete(0, END)
        for i in os.listdir('bill'):
            if i.split(".")[-1] == "txt":
                self.sales_list.insert(END, i)
                self.bill_list.append(i.split(".")[0])

    def get_data(self, ev):
        index = self.sales_list.curselection()
        file_name = self.sales_list.get(index)

        self.bill_area.delete('1.0', END)
        fp = open(f'bill/{file_name}', 'r')
        for i in fp:
            self.bill_area.insert(END, i)
        fp.close()







if __name__ == "__main__":
    root = Tk()
    obj = salesClass(root)
    root.mainloop()
