import time
import random
from process import Process
from min_heap import MinHeap

QUANTUM = 5
NUM_PROCESSES = 10
MIN_BURST = 15
MAX_BURST = 30
TIME_DELAY = 0.3  

def print_status_table(processes):
    """Imprime uma tabela com o estado atual dos processos."""
    print("-" * 35)
    print(f"| {'PID':<4} | {'Total':<5} | {'Rest':<4} | {'Estado':<10} |")
    print("-" * 35)
    for p in processes:
        print(f"| {p.pid:<4} | {p.burst_time:<5} | {p.remaining_time:<4} | {p.state:<10} |")
    print("-" * 35)
    print()

def main():
    # inicializa 10 processos (garantindo pelo menos 3 quantums)
    random.seed(13) 
    
    # lista principal para exibir a tabela
    all_processes = [Process(f"P{i}", random.randint(MIN_BURST, MAX_BURST)) for i in range(1, NUM_PROCESSES + 1)]
    
    # inicializa as filas como MinHeaps
    ready_queue = MinHeap()
    waiting_queue = MinHeap()

    # ove processos iniciais para a fila 'Pronta'
    for p in all_processes:
        p.state = "Pronta"
        ready_queue.insert(p)

    print("Início da simulação")
    print_status_table(all_processes)
    time.sleep(1)

    cycle = 1
    while not ready_queue.is_empty() or not waiting_queue.is_empty():
        print(f"\nCiclo {cycle}")

        if not waiting_queue.is_empty():
            if random.random() < 0.5:
                woken_process = waiting_queue.extract_min()
                woken_process.state = "Pronta"
                ready_queue.insert(woken_process)
                print(f"I/O concluído: {woken_process.pid} -> Pronta")

        # execução na CPU
        if not ready_queue.is_empty():
            # pega o processo de maior prioridade
            current_process = ready_queue.extract_min()
            current_process.state = "Executando"
            
            print(f"-> CPU executando: {current_process.pid}")
            print_status_table(all_processes)
            
            # executa pelo Quantum ou até terminar
            execution_time = min(QUANTUM, current_process.remaining_time)
            
            for tick in range(execution_time):
                # simular execução
                time.sleep(TIME_DELAY)
                current_process.remaining_time -= 1
                
            # roteamento pós-execução
            if current_process.remaining_time == 0:
                current_process.state = "Terminada"
                print(f"{current_process.pid} Terminada.")
            else:
                # simula necessidade de I/O
                if random.random() < 0.2:
                    current_process.state = "Suspensa"
                    waiting_queue.insert(current_process)
                    print(f"{current_process.pid} -> Suspensa (I/O).")
                else:
                    # fim do quantum, volta para Pronta
                    current_process.state = "Pronta"
                    ready_queue.insert(current_process)
                    print(f"{current_process.pid} Fim do Quantum -> Pronta.")
        else:
            print("-> CPU Ociosa (Todos os processos em I/O)")
            time.sleep(TIME_DELAY * QUANTUM)
            
        cycle += 1

    print("\nFim da simulação")
    print_status_table(all_processes)

if __name__ == "__main__":
    main()