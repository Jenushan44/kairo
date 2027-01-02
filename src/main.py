from connections.ssh import connect_ssh
from collectors.system import collect_system_info
import os 
from dotenv import load_dotenv

load_dotenv()

hostname = os.getenv("SSH_HOST")
username = os.getenv("SSH_USERNAME")
port = int(os.getenv("SSH_PORT"))

client = connect_ssh(hostname=hostname, username=username, port=port)

try: 
  info = collect_system_info(client=client)
  print(info)

finally:
  client.close()