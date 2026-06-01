class Process:
    def __init__(self, pid, burst_time):
        self.pid = pid                     # identificador do processo (Process ID)
        self.burst_time = burst_time       # tempo total necessário na CPU
        self.remaining_time = burst_time   # tempo restante (métrica prioritária)
        self.state = "New"                 # estado inicial

    def __lt__(self, other):
        return self.remaining_time < other.remaining_time

    def __str__(self):
        return f"[{self.pid} | Left: {self.remaining_time} | State: {self.state}]"