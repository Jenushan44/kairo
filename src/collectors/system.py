from connections.ssh import exec_command 

def collect_system_info(client): 
  hostname = exec_command(client, "hostname")
  cpu_count = exec_command(client, "nproc")
  kernel = exec_command(client, "uname -r")
  return {"hostname": hostname, "cpu_count": int(cpu_count), "kernel": kernel}
