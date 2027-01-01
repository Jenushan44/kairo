import paramiko
import os 
from dotenv import load_dotenv

def exec_command(client, command): 
  stdin, stdout, stderr = client.exec_command(command)
  output = stdout.read().decode('utf-8').strip()
  return output

client = paramiko.SSHClient()

# loads public host keys of trusted servers from client
client.load_system_host_keys()

load_dotenv()

host = os.getenv("SSH_HOST")
user = os.getenv("SSH_USERNAME")
port = int(os.getenv("SSH_PORT"))

client.connect(hostname=host, port=port, username=user)
hostname = exec_command(client, "hostname")
cpu_count = exec_command(client, 'nproc')
kernel = exec_command(client, 'uname -r')

print(hostname)
print(cpu_count)
print(kernel)

print("SSH connection successfully established")
client.close()