import socket
import threading

# Server configuration
HOST = '127.0.0.1'  # Localhost
PORT = 65432        # Port number

# Function to handle each client
def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    conn.sendall(b"Welcome to MCP Server. Send your keyword and filename separated by comma.\n")
    
    try:
        data = conn.recv(1024).decode().strip()
        if ',' not in data:
            conn.sendall(b"Invalid format! Use keyword,filename\n")
        else:
            keyword, filename = data.split(',', 1)
            try:
                with open(filename, 'r') as f:
                    content = f.read()
                if keyword in content:
                    conn.sendall(f"Keyword '{keyword}' found in {filename}\n".encode())
                else:
                    conn.sendall(f"Keyword '{keyword}' NOT found in {filename}\n".encode())
            except FileNotFoundError:
                conn.sendall(f"File '{filename}' not found.\n".encode())
    except Exception as e:
        conn.sendall(f"Error: {e}\n".encode())
    
    conn.close()
    print(f"[DISCONNECTED] {addr} disconnected.")

# Main server loop
def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[LISTENING] Server listening on {HOST}:{PORT}")
    
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()
        print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

if __name__ == "__main__":
    start_server()

