import subprocess

SERVER_IP = '' #configurar IP 
PORT = 8080

print(f"Iniciando programa de analise com cURL em {SERVER_IP}:{PORT}")
shell_command = f"(echo dir; sleep 1; echo exit; sleep 1) | curl -s --max-time 5 telnet://{SERVER_IP}:{PORT}"

try:
    result = subprocess.run(shell_command, shell=True, capture_output=True, text=True, errors='replace')
    print(result.stdout)
    
    if result.stderr:
        print("\n[ERROS DO cURL]:")
        print(result.stderr)
        
    print("Analise concluida com sucesso.")
    
except Exception as e:
    print(f"Erro na execução da analise: {e}")