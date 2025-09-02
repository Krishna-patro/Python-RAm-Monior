# Python-RAm-Monior
A script to monitor and display system RAM usage.
import psutil

def get_ram_usage():
    """
    Get and print the current RAM usage of the system.
    """
    ram = psutil.virtual_memory()
    total_ram_gb = ram.total / (1024 ** 3)
    used_ram_gb = ram.used / (1024 ** 3)
    free_ram_gb = ram.free / (1024 ** 3)

    print("--- System RAM Usage ---")
    print(f"Total RAM: {total_ram_gb:.2f} GB")
    print(f"Used RAM: {used_ram_gb:.2f} GB")
    print(f"Free RAM: {free_ram_gb:.2f} GB")
    print(f"Used Percentage: {ram.percent}%")

if __name__ == "__main__":
    get_ram_usage()
