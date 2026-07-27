# windows_vpn.py

import subprocess
import ctypes
import sys

from config import VPN_CONFIG, SYSTEM



def is_admin():

    try:
        return ctypes.windll.shell32.IsUserAnAdmin()

    except:

        return False



def run_command(command):

    if SYSTEM["debug"]:

        print("\nCMD:\n")
        print(command)


    result = subprocess.run(

        [
            "powershell",
            "-ExecutionPolicy",
            "Bypass",
            "-Command",
            command
        ],

        capture_output=True,

        text=True

    )


    if result.stdout:

        print(result.stdout)


    if result.stderr:

        print("ERRO:")
        print(result.stderr)


    return result.returncode == 0





def create_vpn():

    name = VPN_CONFIG["name"]
    server = VPN_CONFIG["server"]
    psk = VPN_CONFIG["pre_shared_key"]

    print("Criando VPN:", name)


    # Remove VPN antiga
    run_command(
        f'Remove-VpnConnection -Name "{name}" -Force -ErrorAction SilentlyContinue'
    )


    command = (
        f'Add-VpnConnection '
        f'-Name "{name}" '
        f'-ServerAddress "{server}" '
        f'-TunnelType L2tp '
        f'-L2tpPsk "{psk}" '
        f'-AuthenticationMethod MSChapv2 '
        f'-EncryptionLevel Required '
        f'-RememberCredential '
        f'-Force'
    )


    return run_command(command)





def set_credentials():


    name = VPN_CONFIG["name"]

    user = VPN_CONFIG["username"]

    password = VPN_CONFIG["password"]



    command = f'''

cmdkey /delete:"RAS:{name}"

cmdkey /generic:"RAS:{name}" `

/user:"{user}" `

/pass:"{password}"

'''


    return run_command(command)


def connect_vpn():

    name = VPN_CONFIG["name"]

    user = VPN_CONFIG["username"]

    password = VPN_CONFIG["password"]


    command = (
        f'rasdial "{name}" '
        f'"{user}" '
        f'"{password}"'
    )


    return run_command(command)







def disconnect_vpn():


    name = VPN_CONFIG["name"]


    command = f'''

rasdial "{name}" /disconnect

'''


    return run_command(command)