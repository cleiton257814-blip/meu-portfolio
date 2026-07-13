import os



def limpar_tela():

    os.system('cls' if os.name == 'nt' else 'clear')

    

def verificar_acesso():

    idade = int(input("Digite a sua idade\n"))

    resposta_cadastro = input("VOCE TEM CADASTRO? (SIM / NAO):\n").strip().lower()

    cadastro = resposta_cadastro =="sim"

    limpar_tela()

    if idade >= 18 and cadastro:

        return("acesso completo")

    elif cadastro:

        return("acesso limitado")

    else:

        return("acesso negado")

resultado = verificar_acesso()



print("=" * 30)

print(f"STATUS: {resultado}")

print("=" * 30) 

