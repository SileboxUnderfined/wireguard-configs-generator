from string import Template
from configparser import ConfigParser
from settings import Settings
from nacl.public import PrivateKey, PublicKey
from ipaddress import IPv4Address
import os, base64

def main():
    command_template = Template(
        '/interface wireguard peers add interface=$interface public-key="$public_key" allowed-address=$ip_address/32,$allowed_ips comment="$filename"')

    if not os.path.exists("configs"):
        print("No configs files found")
        return

    if os.path.exists("settings.ini"): settings = Settings.from_file("settings.ini")
    else: settings = Settings.from_input()

    interface_name = input("Interface name: ")

    for file in os.listdir("configs"):
        filepath = os.path.join("configs", file)

        cfg_parser = ConfigParser()
        cfg_parser.read(filepath)

        interface_section = cfg_parser['Interface']
        private_key = interface_section['PrivateKey']
        private_key = base64.b64decode(private_key)
        private_key = PrivateKey(private_key)
        public_key = private_key.public_key
        public_key = base64.b64encode(bytes(public_key)).decode('utf-8')

        ip_address = interface_section['Address'][:-3]

        command_text = command_template.substitute(interface=interface_name,public_key=public_key,ip_address=ip_address,allowed_ips=settings.allowed_ips, filename=file)
        print(command_text)

if __name__ == "__main__":
    main()