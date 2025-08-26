
from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox
import sqlite3
import os

class Login_system:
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

        # === FUNÇÃO PARA REMOVER FUNDO PRETO ===
        def remove_black_background(image):
            data = image.getdata()
            new_data = []
            for item in data:
                # Se for preto ou quase preto
                if item[0] < 30 and item[1] < 30 and item[2] < 30:
                    new_data.append((84, 74, 151, 0))  # Transparente
                else:
                    new_data.append(item)
            image.putdata(new_data)
            return image

        # === IMAGEM GERAL ===
        original = Image.open("images/PNG 2.png").convert("RGBA")
        resized = original.resize((300, 300))  # Reduz o tamanho
        background = Image.new("RGBA", resized.size, (84, 74, 151, 255))
        final_image = Image.alpha_composite(background, resized)
        self.Geral_image = ImageTk.PhotoImage(final_image)
        self.lbl_Geral_image = Label(self.root, image=self.Geral_image, bd=0, bg="#544a97")
        self.lbl_Geral_image.place(x=100, y=40)

        # === IMAGEM DCE COM FUNDO TRATADO ===
        dce = Image.open("images/dce.png").convert("RGBA")
        resized_dce = dce.resize((200, 200))
        dce_no_black = remove_black_background(resized_dce)
        background_dce = Image.new("RGBA", resized_dce.size, (84, 74, 151, 255))
        final_image_dce = Image.alpha_composite(background_dce, dce_no_black)
        self.Dce_image = ImageTk.PhotoImage(final_image_dce)
        self.lbl_Dce_image = Label(self.root, image=self.Dce_image, bd=0, bg="#544a97")
        self.lbl_Dce_image.place(x=130, y=340)

        # === CAMPOS DE LOGIN ===
        self.employeeid = StringVar()
        self.password = StringVar()

        login_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        login_frame.place(x=500, y=50, width=550, height=500)

        title = Label(login_frame, text="LOGIN AFTER IX", font=("times new roman", 30, "bold"), bg="white")
        title.place(x=0, y=40, relwidth=1)

        lbl_employeeid = Label(login_frame, text="Usuário", font=("Andalus", 15), bg="white", fg="#722f37")
        lbl_employeeid.place(x=50, y=110)
        txt_username = Entry(login_frame, textvariable=self.employeeid, font=("times new roman", 15), bg="#ECECEC")
        txt_username.place(x=50, y=140, width=250)

        lbl_pass = Label(login_frame, text="Senha", font=("Andalus", 15), bg="white", fg="#722f37")
        lbl_pass.place(x=50, y=190)
        txt_pass = Entry(login_frame, textvariable=self.password, show="*", font=("times new roman", 15), bg="#ECECEC")
        txt_pass.place(x=50, y=220, width=250)

        btn_login = Button(
            login_frame,
            command=self.login,
            text="Entrar",
            compound=LEFT,
            font=("Arial Rounded MT Bold", 10),
            bg="Black",
            activebackground="black",
            fg="white",
            cursor="hand2",
        )
        btn_login.place(x=50, y=350, width=250, height=35)

    def login(self):
        con = sqlite3.connect(database=r'tbs.db')
        cur = con.cursor()
        try:
            if self.employeeid.get() == "" or self.password.get() == "":
                messagebox.showerror("Erro", "Preencha todos os campos", parent=self.root)
            else:
                cur.execute("SELECT utype FROM employee WHERE eid=? AND pass=?", (self.employeeid.get(), self.password.get()))
                user = cur.fetchone()
                if user is None:
                    messagebox.showerror("Erro", "Usuário/Senha inválido", parent=self.root)
                else:
                    self.root.destroy()
                    if user[0] == "Admin":
                        os.system("python dashboard.py")
                    else:
                        os.system("python billing.py")
                        
        except Exception as ex:
            messagebox.showerror("Erro", f"Erro: {str(ex)}", parent=self.root)

# Execução do app
root = Tk()
obj = Login_system(root)
root.mainloop()
