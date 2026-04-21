from dataclasses import dataclass
from ipaddress import IPv4Address, IPv4Network, ip_network
from configparser import ConfigParser


@dataclass
class Settings:
    endpoint: IPv4Address
    endpoint_port: int
    server_pubkey: str
    allowed_ips: str
    subnet: IPv4Network

    @staticmethod
    def from_file(path: str):
        cfgparser = ConfigParser()
        cfgparser.read(path)
        settings_section = cfgparser['Settings']

        return Settings(
            IPv4Address(settings_section['endpoint']),
            settings_section.getint('endpoint_port'),
            settings_section['server_pubkey'],
            settings_section['allowed_ips'],
            IPv4Network(settings_section['subnet'])
        )

    @staticmethod
    def from_input():
        endpoint = input("Enter endpoint: ")
        endpoint_port = input("Enter endpoint port: ")
        server_pubkey = input("Enter server public key: ")
        allowed_ips = input("Enter allowed IPs: ")
        subnet = ip_network(input("Enter subnet (ex. 192.168.1.0/24): "))

        return Settings(
            IPv4Address(endpoint),
            int(endpoint_port),
            server_pubkey,
            allowed_ips,
            subnet
        )