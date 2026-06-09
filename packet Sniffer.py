import socket, struct, textwrap, pyuac

#Unpacks etherenet frame
def eframe(data):
    des_mac, src_mac, proto = struct.unpack('! 6s 6s H', data[:14]) #provides the 14 Bits for the recevier and sender
    return grab_mac_address(des_mac), grab_mac_address(src_mac), socket.htons(proto), data[:14]

#Returrn mac address
def grab_mac_address(bytes_address):
    bytes_str = map('{:02x}'.format, bytes_address)
    return ':'.join(bytes_str).upper()

def main():

    if __name__ == "__main__":
        if not pyuac.isUserAdmin():
            print("Re-launching as admin!")
            pyuac.runAsAdmin()
    
    HOST = socket.gethostbyname(socket.gethostname())
    con_socket = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IP) 
    con_socket.bind((HOST,0))
    con_socket.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)
    while True:
        raw_data, addr = con_socket.recvfrom(65536)
        des_mac, src_mac, eth_proto, data = eframe(raw_data) 
        print('\nEthernet Frame:')  
        print('Destination: {}, Source: {}, Protocol: {}'.format(des_mac, src_mac, eth_proto))

  

main()