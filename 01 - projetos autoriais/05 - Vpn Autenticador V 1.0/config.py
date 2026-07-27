
# ==============================
# Configuração da VPN L2TP/IPsec
# ==============================

VPN_CONFIG = {
    # Endereço público ou domínio da MikroTik
    "server": "infomaniasistemas.ddns.net",

    # Nome da conexão VPN no Windows
    "name": "VPN-INFOMANIA",

    # Usuário cadastrado no PPP Secret da MikroTik
    "username": "info",

    # Senha do usuário VPN
    "password": "Info2018mani@",

    # Chave pré-compartilhada do IPsec
    "pre_shared_key": "Info2018mani@",

    # Tipo de VPN
    "type": "L2TP",
}


# ==============================
# Configuração do sistema
# ==============================

SYSTEM = {
    # Executar comandos como administrador
    "require_admin": True,

    # Exibir logs no console
    "debug": True,
}


# ==============================
# Mensagens
# ==============================

MESSAGES = {
    "creating": "Criando conexão VPN...",
    "connecting": "Conectando VPN...",
    "success": "VPN conectada com sucesso!",
    "error": "Erro ao conectar VPN."
}