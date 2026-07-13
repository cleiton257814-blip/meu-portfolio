import time
import os

# =====================================================================
# 1. CLASSE REGRA DE NEGÓCIO (Cuida apenas dos dados e valores)
# =====================================================================
class ContaBancaria:
    def __init__(self, saldo_inicial=1200.00):
        self._saldo = saldo_inicial

    def obter_saldo(self):
        return self._saldo

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            return True
        return False

    def sacar(self, valor):
        if 0 < valor <= self._saldo:
            self._saldo -= valor
            return True
        return False


# =====================================================================
# 2. CLASSE DE INTERFACE (Cuida apenas dos Prints, Inputs e Telas)
# =====================================================================
class InterfaceUsuario:
    @staticmethod
    def limpar_tela():
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')

    def exibir_menu(self, saldo):
        print('\n' + '==' * 34)
        print(f"||                                                                ||")
        print(f"||  CAIXA ELETRONICO           | SALDO: R$ {saldo:.2f}            ||")
        print(f"||                                                                ||")
        print('==' * 34)
        print("1 - CONSULTA SALDO") 
        print("2 - DEPOSITAR")
        print("3 - SACAR")
        print("4 - SAIR")

    def exibir_encerramento(self):
        self.limpar_tela()
        time.sleep(2)
        print("||                                                                ||")
        print("||                      CAIXA ELETRONICO                          ||")
        print("||                                                                ||")
        time.sleep(2)
        print("         Obrigado por usar nossos serviços!                  ")
        time.sleep(3)


# =====================================================================
# 3. CLASSE CONTROLADORA (O "Cérebro" que une a Conta e a Tela)
# =====================================================================
class CaixaEletronico:
    def __init__(self):
        # O Caixa cria uma conta e uma interface para trabalhar
        self.conta = ContaBancaria()
        self.tela = InterfaceUsuario()

    def processar_consulta(self):
        print("\nconsultando saldo......")
        time.sleep(1.5)
        self.tela.limpar_tela()
        print(f"\nSeu Saldo é: R$ {self.conta.obter_saldo():.2f}")
        input("\nPressione ENTER para voltar ao menu...")
        self.tela.limpar_tela()

    def processar_deposito(self):
        time.sleep(2)
        valor = float(input("Quanto Deseja Depositar? R$: "))
        print("\n processando depósito....")
        time.sleep(2)
        
        if self.conta.depositar(valor):
            print("Deposito realizado com sucesso!\n")
            self.tela.limpar_tela()
            print(f"Novo Saldo: R$:{self.conta.obter_saldo():.2f}")
        else:
            print("Valor de depósito inválido.")
            
        input("\nPressione ENTER para voltar ao menu...")
        time.sleep(2)
        self.tela.limpar_tela()

    def processar_saque(self):
        valor = float(input("Quanto Deseja Sacar? R$:"))
        self.tela.limpar_tela()
        print("\n verificando saldo . . .\n")
        time.sleep(3)
        
        if self.conta.sacar(valor):
            print(f"Saque realizado com sucesso. Novo Saldo: R$ {self.conta.obter_saldo():.2f}")
        else:
            self.tela.limpar_tela()
            time.sleep(2)
            print("Saldo insuficiente ou valor inválido.")
            
        input("\nPressione ENTER para voltar ao menu...")
        self.tela.limpar_tela()

    def iniciar(self):
        while True:
            # Pega o saldo da classe Conta e passa para a classe Tela exibir
            saldo_atual = self.conta.obter_saldo()
            self.tela.exibir_menu(saldo_atual)

            opcao = input("\n DIGITE UMA DAS OPÇÕES:")
            
            if opcao == "1":
                self.processar_consulta()
            elif opcao == "2":
                self.processar_deposito()
            elif opcao == "3":
                self.processar_saque()
            elif opcao == "4":
                print("\nEncerrando sessão.....")
                time.sleep(4)
                self.tela.exibir_encerramento()
                break
            else:
                print("OPÇÃO INVALIDA, TENTE NOVAMENTE,")


# --- EXECUTANDO O SISTEMA ---
if __name__ == "__main__":
    caixa = CaixaEletronico()
    caixa.iniciar()