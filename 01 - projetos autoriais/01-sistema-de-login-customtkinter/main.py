
import customtkinter as ctk

#configurar a conexao com o Banco de Dados

#configuraçao aparencia 
ctk.set_appearance_mode('dark')
#criaçao das funçoes de funcionalidades
usuarios_validos ={
    "admin" : "1234",
    "root" : "senha123",
    "suporte" : "admin",
    "theo" : "lava"
}

def validar_login():
    user = campo_usuario.get()
    password = campo_senha.get()
   
    resultado = (user in usuarios_validos and usuarios_validos[user] == password)

    if resultado:
        resultado_login.configure(text='login sucess!',
        text_color='green')
        return True
    else:
        resultado_login.configure(text='login error',
        text_color='red')
        return False
#criaçao da janela principal
app = ctk.CTk()
app.title('sistema de login') #cria titulo
app.geometry('300x350')
app.resizable(False, False)#Evita que o usuário redimensione e quebre o layout
#criaçao dos campos
#INFORMAÇOES PARA APRENDIZADO
    #label - nome do campo
    #Entry - referente ao campo 
    #Button - referente ao botao da aplicaçao
#formulario usuario
#LABEL
label_usuario = ctk.CTkLabel(app, text='Usuário:' )#criado variavel com nome de label_usuario ira armazena o texteo do label
label_usuario.pack(pady=(20, 5)) #sera posto no paramentro o espaçamento da label de acordo com o valor desejavel
#ENTRY
campo_usuario = ctk.CTkEntry(app, placeholder_text='Digite seu usuario')
campo_usuario.pack(pady=10)
#formulario senha
#LABEL 
label_senha = ctk.CTkLabel(app, text='Senha:')#criado variavel com nome de campo_senha ira armazena o texteo do label
label_senha.pack(pady=5)
#ENTRY
campo_senha = ctk.CTkEntry(app, placeholder_text='Digite sua Senha', show="*")#criado variavel com nome de campo_senha ira armazena o texteo do label
campo_senha.pack(pady=5)
#button
botao_login = ctk.CTkButton(app,text='Entrar',command=validar_login)
botao_login.pack(pady=20)
#campo feedback de login
resultado_login = ctk.CTkLabel(app,text='')
resultado_login.pack(pady=5)
#criaçao das funçoes de funcionalidade
app.mainloop()
