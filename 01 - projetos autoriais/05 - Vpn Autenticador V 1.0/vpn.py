from windows_vpn import (
    create_vpn,
    set_credentials,
    connect_vpn,
    disconnect_vpn
)

from config import VPN_CONFIG


class MikrotikVPN:
    """
    Classe de controle da VPN L2TP/IPsec
    """

    def __init__(self):
        self.name = VPN_CONFIG["name"]


    def install(self):
        """
        Cria e configura a VPN no Windows
        """

        print("=== INSTALAÇÃO DA VPN ===")

        if not create_vpn():
            print("Falha ao criar VPN")
            return False

        if not set_credentials():
            print("Falha ao cadastrar credenciais")
            return False

        print("VPN instalada corretamente")
        return True



    def connect(self):
        """
        Conecta na VPN
        """

        print("Conectando VPN...")

        if connect_vpn():
            print("VPN conectada")
            return True

        print("Erro ao conectar VPN")
        return False



    def disconnect(self):
        """
        Desconecta VPN
        """

        print("Desconectando VPN...")

        if disconnect_vpn():
            print("VPN desconectada")
            return True

        print("Erro ao desconectar VPN")
        return False



    def status(self):
        """
        Consulta status da VPN
        """

        import subprocess

        result = subprocess.run(
            [
                "powershell",
                "-Command",
                f'Get-VpnConnection -Name "{self.name}"'
            ],
            capture_output=True,
            text=True
        )

        return result.stdout



# Teste direto do módulo
if __name__ == "__main__":

    vpn = MikrotikVPN()

    print(vpn.status())