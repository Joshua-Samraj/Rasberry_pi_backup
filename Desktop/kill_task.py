import os
import subprocess

def kill_port_5000():
    try:
        result = subprocess.run(["sudo", "lsof", "-t", "-i:5000"], capture_output=True, text=True)
        pids = result.stdout.strip().split("\n")
        for pid in pids:
            if pid:
                os.system(f"sudo kill -9 {pid}")
                print(f"Killed process {pid} using port 5000")
    except Exception as e:
        print(f"Error killing process on port 5000: {e}")
if __name__ == "__main__":
    print("Killing previous Flask instances...")
    kill_port_5000()
    print("completed")
