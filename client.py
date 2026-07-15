import socket
import threading
import tkinter as tk

HOST = "127.0.0.1"
PORT = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            chat_box.insert(tk.END, message + "\n")
        except:
            break

def send():
    message = entry.get()

    if message != "":
        client.send(message.encode())
        entry.delete(0, tk.END)

root = tk.Tk()
root.title("Chat Application")
root.geometry("500x500")

chat_box = tk.Text(root, width=60, height=25)
chat_box.pack()

entry = tk.Entry(root, width=40)
entry.pack()

button = tk.Button(root, text="Send", command=send)
button.pack()

thread = threading.Thread(target=receive)
thread.daemon = True
thread.start()

root.mainloop()