import base64, os
from nacl.public import PrivateKey
from settings import Settings
from ipaddress import IPv4Address, ip_address

def generate_keypair():
    private_key = PrivateKey.generate()
    public_key = private_key.public_key

    private_key = base64.b64encode(bytes(private_key)).decode('utf-8')
    public_key = base64.b64encode(bytes(public_key)).decode('utf-8')

    return private_key, public_key

def generate_client(address: str, allowed_ips: str, endpoint: str, endpoint_port: str, server_pubkey: str) -> str:
    private_key, public_key = generate_keypair()

    result_text = ""
    result_text += "[Interface]\n"
    result_text += f"PrivateKey = {private_key}\n"
    result_text += f"# PublicKey = {public_key}\n"
    result_text += f"Address = {address}\n"
    result_text += f"DNS = 8.8.8.8\n"
    result_text += "\n"
    result_text += f"[Peer]\n"
    result_text += f"PublicKey = {server_pubkey}\n"
    result_text += f"AllowedIPs = {address}, {allowed_ips}\n"
    result_text += f"Endpoint = {endpoint}:{endpoint_port}\n"
    result_text += f"PersistentKeepalive = 25"

    return result_text

def write_client(filename: str, text: str):
    if not os.path.exists("configs"):
        os.makedirs("configs")
    path = os.path.join("configs", filename)
    with open(path, "wt") as file:
        file.write(text)

def generate_clients(settings: Settings, start_ip: IPv4Address, count: int):
    next_ip = start_ip
    for i in range(count):
        if next_ip not in settings.subnet:
            print(f"ip {next_ip} not in subnet. stopping")
            break

        client_text = generate_client(str(next_ip), settings.allowed_ips, str(settings.endpoint), str(settings.endpoint_port), settings.server_pubkey)

        write_client(f"client_{i}.conf", client_text)

        print(f"Generated client: {next_ip}")

        next_ip += 1

def main():
    if os.path.exists("settings.ini"):
        settings = Settings.from_file("settings.ini")

    else:
        settings = Settings.from_input()

    start_ip = ip_address(input("Enter start IP: "))
    count = int(input("Enter clients count: "))

    generate_clients(settings, start_ip, count)

    print("all done")

if __name__ == "__main__":
    main()