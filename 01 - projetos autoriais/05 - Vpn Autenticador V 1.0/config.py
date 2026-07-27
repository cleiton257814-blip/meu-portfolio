
# ==============================
# Configuração da VPN L2TP/IPsec
# ==============================

VPN_CONFIG = {
    # Endereço público ou domínio da MikroTik
    "server": "DDNS OU IP PUBLICO DA CONEXÃO",

    # Nome da conexão VPN no Windows
    "name": "NOME DA CONEXÃO",

    # Usuário cadastrado no PPP Secret da MikroTik
    "username": "INSIRA O USUARIO DA VPN",

    # Senha do usuário VPN
    "password": "INSIRA A SENHA DA VPN",

    # Chave pré-compartilhada do IPsec
    "pre_shared_key": "CHAVE IPSEC DA CONEXÃO",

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