import socket

HOST = '127.0.0.1'
PORT = 65432

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print(s.recv(1024).decode())  # Welcome message
        
        keyword = input("Enter keyword: ")
        filename = input("Enter filename: ")
        s.sendall(f"{keyword},{filename}".encode())
        
        result = s.recv(1024).decode()
        print("Server Response:", result)

if __name__ == "__main__":
    main()

