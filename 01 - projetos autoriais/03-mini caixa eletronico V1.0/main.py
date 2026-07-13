import time
import os
def limpar_tela():
    # Se o sistema for Windows (o os.name retorna 'nt'), usamos 'cls
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')
def exibir_menu(saldo):
    print('\n' + '==' * 34)
    print(f"||                                                                ||")
    print(f"||  CAIXA ELETRONICO           | SALDO: R$ {saldo:.2f}            ||")
    print(f"||                                                                ||")
    print('==' * 34)
    print(f"1 - CONSULTA SALDO") 
    print(f"2 - DEPOSITAR")
    print(f"3 - SACAR")
    print(f"4 - SAIR")
    
def consultar_saldo(saldo):
    print("\nconsultando saldo......")
    time.sleep(1.5)
    limpar_tela()
    print(f"\nSeu Saldo é: R$ {saldo:.2f}")
    input("\nPressione ENTER para voltar ao menu...")
    limpar_tela()

def depositar(saldo):
    time.sleep(2)
    valor_deposito = float(input("Quanto Deseja Depositar? R$: "))
    print("\n processando depósito....")
    time.sleep(2)  # Aguarda 2 segundos
    saldo += valor_deposito
    print("Deposito realizado com sucesso!\n")
    limpar_tela()
    print(f"Novo Saldo: R$:{saldo:.2f}")
    input("\nPressione ENTER para voltar ao menu...")
    time.sleep(2)
    limpar_tela()
    return saldo

def sacar (saldo):
    valor_saque = float(input("Quanto Deseja Sacar? R$:"))
    limpar_tela()
    print("\n verificando saldo . . .\n")
    time.sleep(3)
    if valor_saque > saldo:
        limpar_tela()
        time.sleep(2)  # Aguarda 2 segundos
        print("Saldo insuficiente.")
        input("\nPressione ENTER para voltar ao menu...")
        limpar_tela()
        return saldo
    else:
        saldo -= valor_saque   # Subtrai o saque do saldo total
        print(f"Saque realizado com sucesso. Novo Saldo: R$ {saldo:.2f}")
        input("\nPressione ENTER para voltar ao menu...")
        limpar_tela()
        return saldo
def menu_principal():
    saldo = 1200.00

    while True:
        exibir_menu(saldo)

        opcao = input("\n DIGITE UMA DAS OPÇÕES:")
        
        if opcao == "1":
            consultar_saldo(saldo)
        elif opcao == "2":
            saldo = depositar(saldo)
        elif opcao =="3":
            saldo = sacar(saldo)
        elif opcao == "4":
            print("\nEncerrando sessão.....")
            time.sleep(4)
            limpar_tela()
            time.sleep(2)
            print("||                                                                ||")
            print("||                      CAIXA ELETRONICO                          ||")
            print("||                                                                ||")
            time.sleep(2)
            print("             Obrigado por usar nossos serviços!                  ")
            time.sleep(3)
            break
        else:
            print("OPÇÃO INVALIDA, TENTE NOVAMENTE,")
menu_principal()