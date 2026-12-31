import paramiko
import os 
from dotenv import load_dotenv

client = paramiko.SSHClient()

# loads public host keys of trusted servers from client
client.load_system_host_keys()

load_dotenv()

host = os.getenv("SSH_HOST")
user = os.getenv("SSH_USERNAME")
port = int(os.getenv("SSH_PORT"))

client.connect(hostname=host, port=port, username=user)

print("SSH connection successfully established")
client.close()