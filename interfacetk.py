import customtkinter as ctk

ctk.set_appearance_mode("dark")




def validar_login():
    usuario = campo_user.get()
    senha = campo_senha2.get()

    #if usuario == 'admin' and senha == 'admin':











app = ctk.CTk()

app.title("first windows")
app.geometry('300x300')


campo_usuario = ctk.CTkLabel(app,text='usuario')
campo_usuario.pack()

campo_user = ctk.CTkEntry(app, placeholder_text='user name')
campo_user.pack()


campo_senha = ctk.CTkLabel(app,text='senha')
campo_senha.pack(pady=10)

campo_senha2 = ctk.CTkEntry(app, placeholder_text='senha')
campo_senha2.pack()

botao = ctk.CTkButton(app, text='login', command=validar_login)
botao.pack(pady=40)

app.mainloop()