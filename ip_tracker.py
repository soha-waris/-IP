import socket
import requests
import sys
from colorama import Fore, init
from datetime import datetime

init(autoreset=True)

def banner():
    print(Fore.CYAN + "=" * 65)
    print(Fore.RED + "          🔥 ADVANCE IP TRACKER 🔥")
    print(Fore.YELLOW + "        Cyber Security Python Tool")
    print(Fore.WHITE + "          Developed By Soha Waris")
    print(Fore.CYAN + "=" * 65)

def get_local_info():
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        return hostname, local_ip
    except:
        return "N/A", "N/A"

def get_ip_info(ip=None):
    apis = [
        f"http://ip-api.com/json/{ip if ip else ''}",
        f"https://ipwhois.app/json/{ip if ip else ''}"
    ]
    
    for url in apis:
        try:
            response = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success" or "country" in data:
                    return data
        except:
            continue
    return None

def display_results(target_ip=None):
    print(Fore.GREEN + "\n[+] IP TRACKER STARTED")
    print(Fore.WHITE + "-" * 60)

    hostname, local_ip = get_local_info()
    print(Fore.YELLOW + f"  Hostname      : {Fore.WHITE}{hostname}")
    print(Fore.YELLOW + f"  Local IP      : {Fore.WHITE}{local_ip}")

    print(Fore.CYAN + f"\n[+] TARGET IP : {Fore.WHITE}{target_ip if target_ip else 'Your Public IP'}")
    print(Fore.WHITE + "-" * 60)

    info = get_ip_info(target_ip)

    if info:
        print(Fore.YELLOW + f"  Country       : {Fore.WHITE}{info.get('country', info.get('country_name', 'N/A'))}")
        print(Fore.YELLOW + f"  Region        : {Fore.WHITE}{info.get('regionName', info.get('region', 'N/A'))}")
        print(Fore.YELLOW + f"  City          : {Fore.WHITE}{info.get('city', 'N/A')}")
        print(Fore.YELLOW + f"  ISP           : {Fore.WHITE}{info.get('isp', info.get('org', 'N/A'))}")
        print(Fore.YELLOW + f"  Timezone      : {Fore.WHITE}{info.get('timezone', 'N/A')}")

        lat = info.get('lat') or info.get('latitude')
        lon = info.get('lon') or info.get('longitude')
        
        if lat and lon:
            print(Fore.GREEN + "\n[+] LOCATION")
            print(Fore.WHITE + "-" * 40)
            print(Fore.YELLOW + f"  Latitude      : {Fore.WHITE}{lat}")
            print(Fore.YELLOW + f"  Longitude     : {Fore.WHITE}{lon}")
            print(Fore.YELLOW + f"  Google Maps   : {Fore.CYAN}https://maps.google.com/?q={lat},{lon}")
    else:
        print(Fore.RED + "\n[!] IP details nahi mil saki. Internet check karo.")

    try:
        with open("ip_results.txt", "a", encoding="utf-8") as f:
            f.write(f"\n=== {datetime.now()} ===\n")
            f.write(f"Target IP : {target_ip if target_ip else 'Public IP'}\n")
            if info:
                f.write(f"Country   : {info.get('country') or info.get('country_name')}\n")
                f.write(f"City      : {info.get('city')}\n")
                f.write(f"ISP       : {info.get('isp') or info.get('org')}\n")
        print(Fore.MAGENTA + "[✔] Results saved in ip_results.txt")
    except:
        pass

    print(Fore.CYAN + "\n" + "=" * 65 + "\n")

# Main
if __name__ == "__main__":
    banner()
    
    if len(sys.argv) > 1:
        ip = sys.argv[1]
        if ip in ['--help', '-h']:
            print(Fore.YELLOW + "\nUsage: python3 ip_tracker.py [IP]")
            print("Example: python3 ip_tracker.py 8.8.8.8")
        else:
            display_results(ip)
    else:
        print(Fore.YELLOW + "[+] No IP given → Showing your public IP...\n")
        display_results()
