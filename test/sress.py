import subprocess
import time
import sys

def get_gpu_memory_usage():
    result = subprocess.run(['nvidia-smi', '--query-gpu=memory.used', '--format=csv,noheader,nounits'], stdout=subprocess.PIPE)
    memory_used = int(result.stdout.strip())
    return memory_used

def gpu_stress(target_percent):
    print("Starting GPU stress test...")
    start_time = time.time()
    while True:
        current_percent = get_gpu_memory_usage() / 16280 * 100  # Valor aproximado da memória total da sua GPU em MB
        print(f"Current GPU memory usage: {current_percent:.2f}%")

        if current_percent >= target_percent:
            break

    end_time = time.time()
    print(f"GPU stress test completed in {end_time - start_time:.2f} seconds.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python stress_gpu.py <target_percent>")
        sys.exit(1)
    target_percent = float(sys.argv[1])
    if target_percent <= 0 or target_percent > 100:
        print("Please provide a target percentage between 0 and 100.")
        sys.exit(1)
    gpu_stress(target_percent)
