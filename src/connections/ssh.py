import paramiko
import os 
from dotenv import load_dotenv

load_dotenv()

hostname = os.getenv("SSH_HOST")
username = os.getenv("SSH_USERNAME")
port = int(os.getenv("SSH_PORT"))

def connect_ssh(hostname, port, username): 
  client = paramiko.SSHClient()

  # loads public host keys of trusted servers from client
  client.load_system_host_keys()
  client.connect(hostname=hostname, port=port, username=username)
  return client

def exec_command(client, command): 
  stdin, stdout, stderr = client.exec_command(command)
  output = stdout.read().decode('utf-8').strip()
  error = stderr.read().decode('utf-8').strip()
  exit_code = stdout.channel.recv_exit_status()

  if exit_code != 0: 
    raise RuntimeError(f"Command {command} failed with exit code {exit_code}: {error}")
  return output

client = connect_ssh(hostname, port, username)

hostname = exec_command(client, "hostname")
cpu_count = exec_command(client, 'nproc')
kernel = exec_command(client, 'uname -r')

print(hostname)
print(cpu_count)
print(kernel)

print("SSH connection successfully established")
client.close()