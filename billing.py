from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox,ttk
import sqlite3
import time
import os
import tempfile

class billClass:
    def __init__(self,root):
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
        self.cart_list=[]
        self.chk_print=0

        #primeiro cabeçalho
        title = Label(self.root, text="FLUXO DE CAIXA | VENDAS", font=("goudy old style", 20, "bold"), bg="#D25B2D", fg="white")
        title.place(x=0, y=0, relwidth=1, height=50)
        btn_logout = Button(self.root, text="Sair", command=self.root.destroy, font=("goudy old style", 13), bg="white", cursor="hand2")
        btn_logout.place(x=990, y=10, width=100, height=30)
        
        #segundo cabeçalho
        self.lbl_clock = Label(self.root, text="Bem-vindo...!!\t Data: DD-MM-YYYY\t Horas: HH:MM:SS", font=("ARIEL", 15), bg="#4d4d4d", fg="white")
        self.lbl_clock.place(x=0, y=50, relwidth=1, height=30)

        #Parte de pesquisa de faturas 
        ProductFrame1 = Frame(self.root, bd=3, relief=RIDGE, bg="white")
        ProductFrame1.place(x=3, y=81, width=340, height=550)
        pTitle = Label(ProductFrame1, text="Todos Produtos", font=("goudy old style", 15, "bold"), bg="#722F37", fg="white")
        pTitle.pack(side=TOP, fill=X)

        #Parte da pesquisa command=self.show,(COLOCSR DEPOIS NA LINHA 46)
        self.var_search = StringVar()
        ProductFrame2 = Frame(ProductFrame1, bd=4,relief=RIDGE, bg="white")
        ProductFrame2.place(x=1, y=30, width=335, height=90)
        lbl_search = Label(ProductFrame2, text="Pesquisar Produto por nome", font=("ARIAL", 12, "bold"), bg="white", fg="green")
        lbl_search.place(x=5, y=5)
        btn_show_all = Button(ProductFrame2, text="Todos", font=("goudy old style", 15, ),  bd=2, width=4, pady=10,bg="black", fg="white", cursor="hand2")
        btn_show_all.place(x=235, y=8, width=90, height=20)
        
#         self.var_search = StringVar()
#         txt_search = Entry(ProductFrame2, textvariable=self.var_search, font=("goudy old style", 12), bg="#FAEDEA")
#         txt_search.place(x=5, y=35, width=200)

#         btn_search = Button(ProductFrame2, text="Pesquisar", command=self.search, font=("goudy old style", 12), bg="#A04000", fg="white")
#         btn_search.place(x=210, y=35, width=80)
#         txt_search = Entry(ProductFrame2, textvariable=self.var_search, font=("goudy old style", 12))
#         txt_search.place(x=130, y=47, width=110)

#         btn_search = Button(ProductFrame2, text="Pesquisar", font=("goudy old style", 15, ), command=self.search, bg="black")
#         btn_search.place(x=250, y=47, width=100, height=25)
        
#         ProductFrame3 = Frame(self.root, bd=3, relief=RIDGE)
#         ProductFrame3.place(x=2, y=140, width=398, height=385)

#         scrollx = Scrollbar(ProductFrame3, orient=HORIZONTAL)
#         scrolly = Scrollbar(ProductFrame3, orient=VERTICAL)

#         self.product_Table = ttk.Treeview(ProductFrame3, columns=("pid", "itemname", "hsncode", "price", "qty", "discount"), yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
#         scrollx.pack(side=BOTTOM, fill=X)
#         scrolly.pack(side=RIGHT, fill=Y)
#         scrollx.config(command=self.product_Table.xview)
#         scrolly.config(command=self.product_Table.yview)

#         self.product_Table.heading("pid", text="ID")
#         self.product_Table.heading("itemname", text="Prod_Nome")
#         self.product_Table.heading("hsncode", text="HSN")
#         self.product_Table.heading("price", text="Preço")
#         self.product_Table.heading("qty", text="Quantidade")
#         self.product_Table.heading("discount", text="Desconto")

#         self.product_Table["show"] = "headings"

#         self.product_Table.column("pid", width=40)
#         self.product_Table.column("itemname", width=100)
#         self.product_Table.column("hsncode", width=100)
#         self.product_Table.column("price", width=100)
#         self.product_Table.column("qty", width=40)
#         self.product_Table.column("discount", width=100)
#         self.product_Table.pack(fill=BOTH, expand=1)
#         self.product_Table.bind("<ButtonRelease-1>", self.get_data)


#         lbl_note = Label(ProductFrame1, text="Nota: Insira a Quantidade para remover o produto do carrinho", font=("goudy old style", 12), bg="white", fg="red")
#         lbl_note.pack(side=BOTTOM, fill=X)

#         self.var_cname = StringVar()
#         self.var_contact = StringVar()
#         CustomerFrame = Frame(self.root, bd=4, relief=RIDGE, bg="white")
#         CustomerFrame.place(x=420, y=150, width=530, height=70)

#         cTitle = Label(CustomerFrame, text="Detalhes Cliente", font=("goudy old style", 15, "bold"), bg="#722F37", fg="white")
#         cTitle.pack(side=TOP, fill=X)

#         lbl_name = Label(CustomerFrame, text="Nome", font=("goudy old style", 15, "bold"), bg="white", fg="#722F37")
#         lbl_name.place(x=5, y=35)
#         txt_name = Entry(CustomerFrame, textvariable=self.var_cname, font=("goudy old style", 15), bg="#FAEDEA")
#         txt_name.place(x=98, y=35, width=180)

#         lbl_contact = Label(CustomerFrame, text="Contato", font=("goudy old style", 15, "bold"), bg="white", fg="#722F37")
#         lbl_contact.place(x=298, y=35)
#         txt_contact = Entry(CustomerFrame, textvariable=self.var_contact, font=("goudy old style", 13), bg="#FAEDEA")
#         txt_contact.place(x=360, y=35, width=150)

#         self.var_cal_input = StringVar()
#         CalFrame = Frame(self.root, bd=4, relief=RIDGE, bg="white")
#         CalFrame.place(x=5, y=230, width=268, height=300)

#         txt_cal_input = Entry(CalFrame, textvariable=self.var_cal_input, font=("arial", 15, "bold"), bd=10, relief=RIDGE, justify=RIGHT, state="readonly")
#         txt_cal_input.grid(row=0, columnspan=4)

#         btn_8 = Button(CalFrame, text="8", font=("arial", 15, "bold"), command=lambda: self.get_input(8), bd=2, width=4, pady=10, cursor="hand2")
#         btn_7 = Button(CalFrame, text="7", font=("arial", 15, "bold"), command=lambda: self.get_input(7), bd=2, width=4, pady=10, cursor="hand2")
#         btn_9 = Button(CalFrame, text="9", font=("arial", 15, "bold"), command=lambda: self.get_input(9), bd=2, width=4, pady=10, cursor="hand2")
#         btn_sum = Button(CalFrame, text="+", font=("arial", 15, "bold"), command=lambda: self.get_input("+"), bd=2, width=4, pady=10, cursor="hand2")

#         btn_4 = Button(CalFrame, text="4", font=("arial", 15, "bold"), command=lambda: self.get_input(4), bd=2, width=4, pady=10, cursor="hand2")
#         btn_5 = Button(CalFrame, text="5", font=("arial", 15, "bold"), command=lambda: self.get_input(5), bd=2, width=4, pady=10, cursor="hand2")
#         btn_6 = Button(CalFrame, text="6", font=("arial", 15, "bold"), command=lambda: self.get_input(6), bd=2, width=4, pady=10, cursor="hand2")
#         btn_sub = Button(CalFrame, text="-", font=("arial", 15, "bold"), command=lambda: self.get_input("-"), bd=2, width=4, pady=10, cursor="hand2")

#         btn_1 = Button(CalFrame, text="1", font=("arial", 15, "bold"), command=lambda: self.get_input(1), bd=2, width=4, pady=10, cursor="hand2")
#         btn_2 = Button(CalFrame, text="2", font=("arial", 15, "bold"), command=lambda: self.get_input(2), bd=2, width=4, pady=10, cursor="hand2")
#         btn_3 = Button(CalFrame, text="3", font=("arial", 15, "bold"), command=lambda: self.get_input(3), bd=2, width=4, pady=10, cursor="hand2")
#         btn_mul = Button(CalFrame, text="*", font=("arial", 15, "bold"), command=lambda: self.get_input("*"), bd=2, width=4, pady=10, cursor="hand2")

#         btn_0 = Button(CalFrame, text="0", font=("arial", 15, "bold"), command=lambda: self.get_input(0), bd=2, width=4, pady=10, cursor="hand2")
#         btn_c = Button(CalFrame, text="C", font=("arial", 15, "bold"), command=self.clear_cal, bd=2, width=4, pady=10, cursor="hand2")
#         btn_equal = Button(CalFrame, text="=", font=("arial", 15, "bold"), command=self.perform_cal, bd=2, width=4, pady=10, cursor="hand2")
#         btn_div = Button(CalFrame, text="/", font=("arial", 15, "bold"), command=lambda: self.get_input("/"), bd=2, width=4, pady=10, cursor="hand2")
        
#         # CartFrame = Frame(self.root, bd=3, relief=RIDGE)
#         # CartFrame.place(x=280, y=230, width=245, height=300)
#         CartFrame = Frame(self.root, bd=3, relief=RIDGE, bg="white")
#         CartFrame.place(x=310, y=55, width=600, height=410)
#         self.cartTitle = Label(CartFrame, text="Carrinho \n Total Produtos: [0]", font=("goudy old style", 10, "bold"), bg="#722F37", fg="white")
#         self.cartTitle.pack(side=TOP, fill=X)

#         scrolly = Scrollbar(CartFrame, orient=VERTICAL)
#         scrollx = Scrollbar(CartFrame, orient=HORIZONTAL)

#         self.cartTable = ttk.Treeview(CartFrame, columns=("pid", "itemname", "hsncode", "price", "qty", "discount"), yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
#         scrollx.pack(side=BOTTOM, fill=X)
#         scrolly.pack(side=RIGHT, fill=Y)
#         scrollx.config(command=self.cartTable.xview)
#         scrolly.config(command=self.cartTable.yview)

#         self.cartTable.heading("pid", text="ID")
#         self.cartTable.heading("itemname", text="Prod_Nome")
#         self.cartTable.heading("hsncode", text="HSN")
#         self.cartTable.heading("price", text="Preço")
#         self.cartTable.heading("qty", text="Qtidade")
#         self.cartTable.heading("discount", text="Desconto")

#         self.cartTable["show"] = "headings"

#         self.cartTable.column("pid", width=30)
#         self.cartTable.column("itemname", width=100)
#         self.cartTable.column("hsncode", width=100)
#         self.cartTable.column("price", width=90)
#         self.cartTable.column("qty", width=30)
#         self.cartTable.column("discount", width=100)

#         self.cartTable.pack(fill=BOTH, expand=1)
#         self.cartTable.bind("<ButtonRelease-1>", self.get_data_cart)

#         self.var_pid=StringVar()
#         self.var_pname=StringVar()
#         self.var_hsncode=StringVar()
#         self.var_price=StringVar()
#         self.var_qty=StringVar()
#         self.var_stock=StringVar()
#         self.var_discount=StringVar()

        
#         Add_cartWidgetsFrame = Frame(self.root, bd=3, relief=RIDGE, bg="white")
#         Add_cartWidgetsFrame.place(x=310, y=470, width=340, height=115)

#         lbl_p_name=Label(Add_cartWidgetsFrame,text="Pro_Nome",font=("goudy old style",13,"bold"),bg="white",fg="#722F37").place(x=5,y=5)
#         txt_p_name=Entry(Add_cartWidgetsFrame,textvariable=self.var_pname,font=("goudy old style",12),bg="#FAEDEA",state='readonly').place(x=120,y=5,width=150)

#         lbl_p_price=Label(Add_cartWidgetsFrame,text="Preco Unidade ",font=("goudy old style",13,"bold"),bg="white",fg="#722F37").place(x=280,y=5)
#         txt_p_price=Entry(Add_cartWidgetsFrame,textvariable=self.var_price,font=("goudy old style",12),bg="#FAEDEA",state='readonly').place(x=400,y=5,width=120)

#         lbl_p_qty=Label(Add_cartWidgetsFrame,text="Qde",font=("goudy old style",13,"bold"),bg="white",fg="#722F37").place(x=390,y=30)
#         txt_p_qty=Entry(Add_cartWidgetsFrame,textvariable=self.var_qty,font=("goudy old style",12),bg="#FAEDEA").place(x=460,y=30,width=60)

#         self.lbl_inStock = Label(Add_cartWidgetsFrame, text="Em_estoque [0]", font=("goudy old style", 12, "bold"), bg="white", fg="green")
#         self.lbl_inStock.place(x=5, y=30)

#         btn_clear_cart=Button(Add_cartWidgetsFrame,text="Limpar",command=self.clear_cart,font=("goudy old style",10,"bold"),bg="#722F37",fg="white").place(x=5,y=75,height=30,width=100)

#         btn_add_cart=Button(Add_cartWidgetsFrame,text="| Atualizar carrinho",command=self.add_update_cart,font=("goudy old style",10,"bold"),bg="green",fg="white").place(x=120,y=75,height=30,width=150)

#         billFrame = Frame(self.root, bd=3, relief=RIDGE, bg="white")
#         billFrame.place(x=915, y=55, width=360, height=410)

#         btitle=Label(billFrame,text="Área de fatura do cliente",font=("goudy old style",15,"bold"),bg="Olive",fg="white")
#         btitle.pack(side=TOP,fill=X)

#         scrolly=Scrollbar(billFrame,orient=VERTICAL)
#         scrolly.pack(side=RIGHT,fill=Y)

#         self.txt_bill_area=Text(billFrame,yscrollcommand=scrolly.set)
#         self.txt_bill_area.pack(fill=BOTH,expand=1)
#         scrolly.config(command=self.txt_bill_area.yview)

#         billMenuFrame = Frame(self.root, bd=3, relief=RIDGE, bg="white")
#         billMenuFrame.place(x=915, y=470, width=360, height=115)

#         btn_generate_bill=Button(billMenuFrame,text="Gerar Fatura",command=self.generate_bill,font=("goudy old style",15,"bold"),bg="blue",fg="white")
#         btn_generate_bill.place(x=50,y=10,width=200,height=50)

#         btn_clear_all=Button(billMenuFrame,text="Limpar tudo",command=self.clear_all,font=("goudy old style",15,"bold"),bg="Olive",fg="white")
#         btn_clear_all.place(x=360,y=10,width=160,height=50)

#         btn_print=Button(billMenuFrame,text="Imprimir fatura",command=self.print_bill,font=("goudy old style",15,"bold"),bg="Olive",fg="white")
#         btn_print.place(x=50,y=75,width=470,height=50)

#         self.show()
#         self.update_date_time()
        
    
    
#     def get_input(self, num):
#         xnum = self.var_cal_input.get() + str(num)
#         self.var_cal_input.set(xnum)
        
#     def clear_cal(self):
#         self.var_cal_input.set('')

#     def perform_cal(self):
#         try:
#             result = self.var_cal_input.get()
#             self.var_cal_input.set(eval(result))
#         except Exception as e:
#             messagebox.showerror("Erro", "Entrada inválida para cálculo.", parent=self.root)

#     def show(self):
#         con = sqlite3.connect(database='tbs.db')
#         cur = con.cursor()
#         try:
#             cur.execute("Select pid, itemname, hsncode, price, qty, discount from stock")
#             rows = cur.fetchall()
#             self.product_Table.delete(*self.product_Table.get_children())
#             for row in rows:
#                 self.product_Table.insert('', END, values=row)
#         except Exception as ex:
#             messagebox.showerror("Erro", f"Erro devido a: {str(ex)}", parent=self.root)
#         finally:
#             con.close()
            
            
#     def search(self):
#         con = sqlite3.connect(database='tbs.db')
#         cur = con.cursor()
#         try:
#             if self.var_search.get() == "":
#                 messagebox.showerror("Erro", "A entrada de pesquisa deve ser obrigatória", parent=self.root)
#             else:
#                 cur.execute("select pid, itemname, hsncode, price, qty, discount from stock where itemname LIKE ?", ('%'+self.var_search.get()+'%',))
#                 rows = cur.fetchall()
#                 if len(rows) != 0:
#                     self.product_Table.delete(*self.product_Table.get_children())
#                     for row in rows:
#                         self.product_Table.insert('', END, values=row)
#                 else:
#                     messagebox.showerror("Erro", "Nenhum registro encontrado!!!", parent=self.root)
#         except Exception as ex:
#             messagebox.showerror("Erro", f"Erro devido a: {str(ex)}", parent=self.root)
#         finally:
#             con.close()
    
    
    
#     def get_data(self, ev):
#         selected = self.product_Table.focus()
#         data = self.product_Table.item(selected)
#         row = data['values']
#         if row:
#             self.var_pid.set(row[0])
#             self.var_pname.set(row[1])
#             self.var_hsncode.set(row[2])
#             self.var_price.set(row[3])
#             self.var_qty.set("1")
#             self.var_stock.set(row[4])
#             self.var_discount.set(row[5])

#     def get_data_cart(self, ev):
#         f = self.cartTable.focus()
#         content = self.cartTable.item(f)
#         row = content['values']
#         if row:
#             self.var_pid.set(row[0])
#             self.var_pname.set(row[1])
#             self.var_hsncode.set(row[2])
#             self.var_price.set(row[3])
#             self.var_stock.set(row[4])
#             self.var_discount.set(row[5])

#     def get_data_cart(self,ev):
#         f = self.cartTable.focus()
#         content = (self.cartTable.item(f))
#         row = content['values']
#         self.var_pid.set(row[0])
#         self.var_pname.set(row[1])
#         self.var_hsncode.set(row[2])
#         self.var_price.set(row[3])
#         self.var_stock.set(row[4])
#         self.lbl_inStock.config(text=f"Em_estoque [{str(row[4])}]")
#         self.var_stock.set(row[4])
#         self.var_discount.set(row[5])

#     def add_update_cart(self):
#         if self.var_pid.get() == "":
#             messagebox.showerror("Erro", "Selecione o produto da lista", parent=self.root)
#         elif self.var_qty.get() == "":
#             messagebox.showerror("Erro", "Quantidade necessária", parent=self.root)
#         elif int(self.var_qty.get()) > int(self.var_stock.get()):
#             messagebox.showerror("Erro", "Quantidade inválida", parent=self.root)
#         else:
#             price_cal = self.var_price.get()
#             cart_data = [
#                 self.var_pid.get(),
#                 self.var_pname.get(),
#                 self.var_hsncode.get(),
#                 price_cal,
#                 self.var_qty.get(),
#                 self.var_discount.get()]
            
#             present='no'
#             index_=0
#             for row in self.cart_list:
#                 if self.var_pid.get()==row[0]:
#                     present='yes'
#                     break
#                 index_+=1
                
#             if present=='yes':
#                 op=messagebox.askyesno('Confirmar',"Produto já presente/Deseja atualiza| Remover do carrinho",parent=self.root)
#                 if op==True:
#                     if self.var_qty.get()=="0":
#                         self.cart_list.pop(index_)
#                     else:
#                         self.cart_list[index_][4]=self.var_qty.get()
#             else:
#                 self.cart_list.append(cart_data)
#             self.show_cart()
#             self.bill_updates()
    
#     def bill_updates(self):
#         self.total_sales = 0
#         self.actualprice = 0
#         self.total_sales = 0
#         self.discount = 0
#         self.total_invoice_amount = 0
#         self.total_sgst = 0
#         self.total_cgst = 0
#         self.total_gst = 0
        
#         if self.discount > 0:
#             for row in self.cart_list:
#                 self.actual_price=float(row[3])*float(row[4])
                
#                 self.discount=(self.actualprice*int(row[5]))/100
#                 self.reducedpay=self.actualprice+float(self.reducedpay)
#                 self.total_sales=self.total_sales+float(self.reducedpay)
#                 self.total_gst=(self.total_sales*int(18))/100
#                 self.total_sgst=self.total_gst/2
#                 self.total_cgst=self.total_gst/2
#                 self.total_invoice_amount=self.total_sales+self.total_gst
#             print(str(self.total_sales))
#             print(str(self.total_invoice_amount))
#         else:
#             for row in self.cart_list:
                
#                 self.actualprice=(float(row[3]))*float(row[4])
#                 self.total_sales=self.total_sales+self.actualprice
#                 self.total_gst=(self.total_sales*int(18))/100
#                 self.total_sgst=self.total_gst/2
#                 self.total_cgst=self.total_gst/2
#                 self.total_invoice_amount=self.total_sales+self.total_gst
            
#                 print(str(self.total_sales))
#                 print(self.total_invoice_amount)

#     def show_cart(self):
#         try:
#             self.cartTable.delete(*self.cartTable.get_children())
#             for row in self.cart_list:
#                 self.cartTable.insert('', END, values=row)
#         except Exception as ex:
#             messagebox.showerror("Erro", f"Erro devido a: {str(ex)}", parent=self.root)

#     def generate_bill(self):
#         if self.var_cname.get() == "" or self.var_contact.get() == "":
#             messagebox.showerror("Erro", "Detalhes do cliente são obrigatórios", parent=self.root)
#         elif len(self.cart_list) == 0:
#             messagebox.showerror("Erro", "Adicione o produto ao carrinho", parent=self.root)
#         else:
#             self.bill_top()
#             self.bill_middle()
#             self.bill_bottom()

#             fp = open(f'bill/{str(self.invoice)}.txt', 'w')
#             fp.write(self.txt_bill_area.get('1.0', END))
#             fp.close()
#             messagebox.showinfo("Salvo", "A fatura foi gerada/salva no backend",paren=self.root)
#             self.chk_print=1
    
#     def bill_top(self):
#         self.invoice = int(time.strftime("%H%M%S")) + int(time.strftime("%d%m%Y"))
#         bill_top_temp = f'''
# \tDesenvolvido pela Atlética de T.I Uninove
# \t Modelo experimental


# {str("="*70)}
# Nome Cliente: {self.var_cname.get()}
# Contato Nº: {self.var_contact.get()}
# Nota Nº: {str(self.invoice)}\t\tDate: {str(time.strftime("%d/%m/%Y"))}
# {str("="*70)}
# Nome\t\t\tHSN\tQde\t\tPreco\t\tDesconto
# {str("="*70)}
#     '''
#         self.txt_bill_area.delete('1.0', END)
#         self.txt_bill_area.insert('1.0', bill_top_temp)

#     def bill_bottom(self):
#         bill_bottom_temp = f'''
# {str("="*70)}
# Total Vendas (A)\t\t\t\t\t\tR$ {self.total_sales}
# Total Taxa (9%)\t\t\t\t\t\tR$ {self.total_sgst}
# Total Bens_ser (18%) (B)\t\t\t\t\tR$ {self.total_cgst}
# Valor Da Fatura (A+B))\t\t\t\t\tR$ {self.total_invoice_amount}
#         '''
#         self.txt_bill_area.insert(END,bill_bottom_temp)
    
#     def bill_middle(self):
#         con = sqlite3.connect(database='tbs.db')
#         cur = con.cursor()
#         try:
#             for row in self.cart_list:
#                 pid = row[0]
#                 name = row[1]
#                 discount = row[5]

#                 qty = int(row[6]) - int(row[4])

#                 price = float(row[3]) * int(row[4])
#                 price = str(price)
#                 self.txt_bill_area.insert(END, "\n " + name + "\t\t" + row[2] + "\t" + row[4] + "\t\tRs." + price + "\t" + discount)

#                 cur.execute('Update stock set qty=? where pid=?', (
#                     qty,
#                     pid
#                 ))
#                 con.commit()
#             con.close()
#             self.show()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Erro devido a: {str(ex)}", parent=self.root)
    
#     def clear_cart(self):
#         self.var_pid.set('')
#         self.var_pname.set('')
#         self.var_hnscode.set('')
#         self.var_price.set('')
#         self.var_qty.set('')
#         self.var_stock.set('')
#         self.var_discount.set('')

#     def clear_all(self):
#         del self.cart_list[:]
#         self.var_cname.set('')
#         self.var_contact.set('')
#         self.txt_bill_area.delete('1.0', END)
#         self.cartTitle.config(text="Carrinho \t Total de produtos: [0]")
#         self.var_search.set('')
#         self.show()
#         self.clear_cart()
#         self.show_cart()
#         self.chk_print = 0
        
#     def update_date_time(self):
#         import time
#         current_time = time.strftime("%d-%m-%Y %H:%M:%S")
#         self.lbl_clock.config(text=f"Bem-vindo...!!\t Data e Hora: {current_time}")
#         self.root.after(1000, self.update_date_time)

#     def print_bill(self):
#         if self.chk_print==1:
#             messagebox.showinfo("Imprimir","Aguarde a impressão", parent=self.root)
#             new_file=tempfile.mktemp('.txt')
#             open(new_file,'w').write(self.txt_bill_area.get('1.0',END))
#             os.startfile(new_file,'print')
#         else:
#             messagebox.showinfo("Imprimir","Por favor, gere a fatura para imprimir o recibo", parent=self.root)
        
#     def logout(self):
#         self.root.destroy()
#         os.system("python login.py")

if __name__=="__main__":
    root = Tk()
    obj = billClass(root)
    root.mainloop()



