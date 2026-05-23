#!/usr/bin/env python3
# FREDDY UNIVERSAL - Works on EVERY OS with LOOP INSTALLATION

import os
import sys
import subprocess
import time
import platform
import shutil
import tempfile
import urllib.request
import json
from pathlib import Path

# Colors
R = '\033[91m'
G = '\033[92m'
Y = '\033[93m'
B = '\033[94m'
M = '\033[95m'
C = '\033[96m'
W = '\033[97m'
RS = '\033[0m'
BD = '\033[1m'

HOME = str(Path.home())
OS_TYPE = "unknown"

# Detect OS properly
if os.path.exists("/data/data/com.termux"):
    OS_TYPE = "termux"
elif sys.platform == "darwin":
    OS_TYPE = "macos"
elif sys.platform == "win32" or sys.platform == "cygwin" or os.environ.get('WSLENV'):
    OS_TYPE = "windows"
elif sys.platform == "linux":
    if os.path.exists("/etc/debian_version"):
        OS_TYPE = "debian"
    elif os.path.exists("/etc/arch-release"):
        OS_TYPE = "arch"
    elif os.path.exists("/etc/fedora-release"):
        OS_TYPE = "fedora"
    else:
        OS_TYPE = "linux"
else:
    OS_TYPE = "linux"

def run_command(cmd, capture=True, timeout=180):
    """Run command with timeout"""
    try:
        if capture:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
            return result.returncode, result.stdout, result.stderr
        else:
            subprocess.run(cmd, shell=True, timeout=timeout)
            return 0, "", ""
    except subprocess.TimeoutExpired:
        return 1, "", "Command timed out"
    except Exception as e:
        return 1, "", str(e)

def is_installed(tool):
    """Check if tool is installed across OS"""
    tool_binaries = {
        "nmap": ["nmap", "nmap.exe"],
        "hydra": ["hydra", "hydra.exe"],
        "sqlmap": ["sqlmap", "sqlmap.exe"],
        "gobuster": ["gobuster", "gobuster.exe"],
        "nikto": ["nikto", "nikto.exe"],
        "john": ["john", "john.exe", "johnny"],
        "aircrack-ng": ["aircrack-ng", "aircrack-ng.exe"],
        "curl": ["curl", "curl.exe"],
        "wget": ["wget", "wget.exe"],
        "git": ["git", "git.exe"],
        "python": ["python3", "python", "python.exe"],
        "ping": ["ping", "ping.exe"],
        "traceroute": ["traceroute", "tracert", "tracert.exe"],
        "nslookup": ["nslookup", "nslookup.exe"],
        "whois": ["whois", "whois.exe"],
        "termshark": ["termshark", "termshark.exe"],
        "tshark": ["tshark", "tshark.exe"],
        "masscan": ["masscan", "masscan.exe"],
        "ffuf": ["ffuf", "ffuf.exe"],
        "dirb": ["dirb", "dirb.exe"],
        "wfuzz": ["wfuzz", "wfuzz.exe"],
        "subfinder": ["subfinder", "subfinder.exe"],
        "amass": ["amass", "amass.exe"],
        "httpx": ["httpx", "httpx.exe"],
        "nuclei": ["nuclei", "nuclei.exe"],
        "katana": ["katana", "katana.exe"],
        "theharvester": ["theharvester", "theharvester.exe", "theHarvester"],
        "recon-ng": ["recon-ng", "recon-ng.exe"],
        "sherlock": ["sherlock", "sherlock.exe"],
        "holehe": ["holehe", "holehe.exe"],
        "dnsrecon": ["dnsrecon", "dnsrecon.exe"],
        "gau": ["gau", "gau.exe"],
        "xsstrike": ["xsstrike", "xsstrike.exe"],
        "dalfox": ["dalfox", "dalfox.exe"],
        "hashcat": ["hashcat", "hashcat.exe"],
        "netstat": ["netstat", "netstat.exe"],
        "ssh": ["ssh", "ssh.exe"],
        "telnet": ["telnet", "telnet.exe"],
        "openssl": ["openssl", "openssl.exe"],
        "gpg": ["gpg", "gpg.exe", "gpg2"],
        "tcpdump": ["tcpdump", "tcpdump.exe"],
        "zap": ["zap", "zap.bat", "zap.sh"],
        "burpsuite": ["burpsuite", "burpsuite.exe", "burpsuite.bat"],
        "metasploit": ["msfconsole", "msfconsole.exe", "msfconsole.bat"],
        "msfvenom": ["msfvenom", "msfvenom.exe"]
    }
    
    binaries = tool_binaries.get(tool.lower(), [tool.lower(), tool.lower() + ".exe"])
    for binary in binaries:
        if shutil.which(binary):
            return True
    return False

def install_with_loop(tool_name, package_names, categories):
    """LOOP INSTALLATION - Tries EVERY method until one works"""
    print(f"{Y}📦 Installing {tool_name}...{RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    
    installation_methods = []
    
    # Build ALL possible installation methods based on OS
    if OS_TYPE == "termux":
        for pkg in package_names:
            installation_methods.extend([
                ("pkg", f"pkg install -y {pkg}"),
                ("apt", f"apt install -y {pkg}"),
                ("pip", f"pip install {pkg}"),
                ("pip3", f"pip3 install {pkg}")
            ])
    
    elif OS_TYPE == "debian" or OS_TYPE == "linux":
        for pkg in package_names:
            installation_methods.extend([
                ("apt", f"sudo apt update && sudo apt install -y {pkg}"),
                ("apt-get", f"sudo apt-get update && sudo apt-get install -y {pkg}"),
                ("snap", f"sudo snap install {pkg}"),
                ("flatpak", f"flatpak install flathub {pkg} -y"),
                ("pip", f"pip3 install {pkg}"),
                ("pip", f"python3 -m pip install {pkg}")
            ])
    
    elif OS_TYPE == "arch":
        for pkg in package_names:
            installation_methods.extend([
                ("pacman", f"sudo pacman -S --noconfirm {pkg}"),
                ("yay", f"yay -S --noconfirm {pkg}"),
                ("paru", f"paru -S --noconfirm {pkg}"),
                ("pip", f"pip install {pkg}")
            ])
    
    elif OS_TYPE == "fedora":
        for pkg in package_names:
            installation_methods.extend([
                ("dnf", f"sudo dnf install -y {pkg}"),
                ("rpm", f"sudo rpm -ivh {pkg}"),
                ("pip", f"pip install {pkg}")
            ])
    
    elif OS_TYPE == "macos":
        for pkg in package_names:
            installation_methods.extend([
                ("brew", f"brew install {pkg}"),
                ("port", f"sudo port install {pkg}"),
                ("pip", f"pip3 install {pkg}")
            ])
    
    elif OS_TYPE == "windows":
        for pkg in package_names:
            installation_methods.extend([
                ("choco", f"choco install {pkg} -y"),
                ("winget", f"winget install {pkg}"),
                ("scoop", f"scoop install {pkg}"),
                ("pip", f"pip install {pkg}")
            ])
    
    # Add universal methods
    installation_methods.extend([
        ("docker", f"docker pull {package_names[0]}"),
        ("go", f"go install github.com/{package_names[0]}@latest"),
        ("git", f"git clone https://github.com/{package_names[0]}.git /tmp/{tool_name} && cd /tmp/{tool_name} && make install"),
        ("curl_binary", f"curl -L https://github.com/{package_names[0]}/{package_names[0]}/releases/latest/download/{tool_name} -o /usr/local/bin/{tool_name} && chmod +x /usr/local/bin/{tool_name}")
    ])
    
    # Special installation for specific tools
    if tool_name.lower() == "termshark":
        installation_methods.insert(0, ("termshark_special", "go install github.com/gcla/termshark/cmd/termshark@latest"))
        installation_methods.insert(1, ("termshark_special", "sudo apt install -y termshark"))
    
    if tool_name.lower() == "metasploit":
        installation_methods.insert(0, ("metasploit_special", "curl https://raw.githubusercontent.com/rapid7/metasploit-omnibus/master/config/templates/metasploit-framework-wrappers/msfupdate.erb > msfinstall && chmod 755 msfinstall && ./msfinstall"))
    
    # LOOP through all methods until one works
    tried_methods = []
    for method_name, cmd in installation_methods:
        if method_name in tried_methods:
            continue
        tried_methods.append(method_name)
        
        print(f"{C}  🔄 Trying {method_name}...{RS}")
        code, stdout, stderr = run_command(cmd)
        
        if code == 0:
            print(f"{G}  ✅ SUCCESS! {tool_name} installed via {method_name}!{RS}")
            return True
        else:
            print(f"{R}  ❌ Failed via {method_name}{RS}")
            if stdout:
                print(f"     {stdout[:100]}")
    
    print(f"{R}❌ ALL installation methods failed for {tool_name}{RS}")
    print(f"{Y}💡 Try manual installation: {package_names[0]}{RS}")
    return False

def clear_screen():
    os.system('clear' if OS_TYPE != 'windows' else 'cls')

def print_banner():
    clear_screen()
    print(f"{BD}{C}╔══════════════════════════════════════════════════════════════════╗{RS}")
    print(f"{BD}{C}║                    🛠️  FREDDY UNIVERSAL v8.0 🛠️                    ║{RS}")
    print(f"{BD}{C}║           WORKS ON EVERY OS - LOOP INSTALLATION ENGINE            ║{RS}")
    print(f"{C}╠══════════════════════════════════════════════════════════════════╣{RS}")
    print(f"{M}║   ███████╗██████╗ ███████╗██████╗ ██████╗ ██╗   ██╗              ║{RS}")
    print(f"{M}║   ██╔════╝██╔══██╗██╔════╝██╔══██╗██╔══██╗╚██╗ ██╔╝              ║{RS}")
    print(f"{M}║   █████╗  ██████╔╝█████╗  ██║  ██║██║  ██║ ╚████╔╝               ║{RS}")
    print(f"{M}║   ██╔══╝  ██╔══██╗██╔══╝  ██║  ██║██║  ██║  ╚██╔╝                ║{RS}")
    print(f"{M}║   ██║     ██║  ██║███████╗██████╔╝██████╔╝   ██║                 ║{RS}")
    print(f"{M}║   ╚═╝     ╚═╝  ╚═╝╚══════╝╚═════╝ ╚═════╝    ╚═╝                 ║{RS}")
    print(f"{C}╠══════════════════════════════════════════════════════════════════╣{RS}")
    print(f"{G}║         🖥️  OS: {platform.system():<10} {platform.release():<30}║{RS}")
    print(f"{G}║         🔄 Loop Installation: Will try ALL methods until success  ║{RS}")
    print(f"{C}╚══════════════════════════════════════════════════════════════════╝{RS}\n")

# ============================================
# COMPLETE TOOLS DATABASE
# ============================================
TOOLS_DATABASE = {
    # Network Scanning (Works on ALL OS)
    "1":  {"name": "NMAP", "packages": ["nmap", "nmap", "nmap"], "desc": "Network scanner", "category": "🌐 NETWORK"},
    "2":  {"name": "MASSCAN", "packages": ["masscan", "masscan", "masscan"], "desc": "Fast port scanner", "category": "🌐 NETWORK"},
    "3":  {"name": "ZMAP", "packages": ["zmap", "zmap", "zmap"], "desc": "Internet scanner", "category": "🌐 NETWORK"},
    "4":  {"name": "TERMSHARK", "packages": ["termshark", "termshark", "termshark"], "desc": "Terminal Wireshark", "category": "🌐 NETWORK"},
    "5":  {"name": "TSHARK", "packages": ["tshark", "wireshark-cli", "tshark"], "desc": "CLI packet analyzer", "category": "🌐 NETWORK"},
    "6":  {"name": "TCPDUMP", "packages": ["tcpdump", "tcpdump", "tcpdump"], "desc": "Packet capture", "category": "🌐 NETWORK"},
    "7":  {"name": "TRACEROUTE", "packages": ["traceroute", "traceroute", "traceroute"], "desc": "Path tracing", "category": "🌐 NETWORK"},
    "8":  {"name": "NETSTAT", "packages": ["net-tools", "net-tools", "netstat"], "desc": "Network stats", "category": "🌐 NETWORK"},
    "9":  {"name": "NC", "packages": ["netcat", "netcat-openbsd", "ncat"], "desc": "Netcat swiss army knife", "category": "🌐 NETWORK"},
    "10": {"name": "PING", "packages": ["iputils-ping", "inetutils", "ping"], "desc": "ICMP echo test", "category": "🌐 NETWORK"},
    
    # Password Cracking
    "11": {"name": "HYDRA", "packages": ["hydra", "hydra", "hydra"], "desc": "Login cracker", "category": "🔐 PASSWORD"},
    "12": {"name": "JOHN", "packages": ["john", "john", "john"], "desc": "John the Ripper", "category": "🔐 PASSWORD"},
    "13": {"name": "HASHCAT", "packages": ["hashcat", "hashcat", "hashcat"], "desc": "Password recovery", "category": "🔐 PASSWORD"},
    
    # Web Penetration
    "14": {"name": "SQLMAP", "packages": ["sqlmap", "sqlmap", "sqlmap"], "desc": "SQL injection", "category": "💉 WEB"},
    "15": {"name": "XSSTRIKE", "packages": ["xsstrike", "xsstrike", "xsstrike"], "desc": "XSS scanner", "category": "💉 WEB"},
    "16": {"name": "DALFOX", "packages": ["dalfox", "dalfox", "dalfox"], "desc": "XSS scanner", "category": "💉 WEB"},
    "17": {"name": "NIKTO", "packages": ["nikto", "nikto", "nikto"], "desc": "Web scanner", "category": "💉 WEB"},
    "18": {"name": "WPSCAN", "packages": ["wpscan", "wpscan", "wpscan"], "desc": "WordPress scanner", "category": "💉 WEB"},
    
    # Directory Brute Forcing
    "19": {"name": "GOBUSTER", "packages": ["gobuster", "gobuster", "gobuster"], "desc": "Directory brute", "category": "🔍 DIRECTORY"},
    "20": {"name": "DIRB", "packages": ["dirb", "dirb", "dirb"], "desc": "Web content scanner", "category": "🔍 DIRECTORY"},
    "21": {"name": "DIRSEARCH", "packages": ["dirsearch", "dirsearch", "dirsearch"], "desc": "Path scanner", "category": "🔍 DIRECTORY"},
    "22": {"name": "FFUF", "packages": ["ffuf", "ffuf", "ffuf"], "desc": "Fast fuzzer", "category": "🔍 DIRECTORY"},
    "23": {"name": "WFUZZ", "packages": ["wfuzz", "wfuzz", "wfuzz"], "desc": "Web fuzzer", "category": "🔍 DIRECTORY"},
    
    # Subdomain Enumeration
    "24": {"name": "SUBFINDER", "packages": ["subfinder", "subfinder", "subfinder"], "desc": "Subdomain finder", "category": "🎯 SUBDOMAIN"},
    "25": {"name": "ASSETFINDER", "packages": ["assetfinder", "assetfinder", "assetfinder"], "desc": "Asset finder", "category": "🎯 SUBDOMAIN"},
    "26": {"name": "AMASS", "packages": ["amass", "amass", "amass"], "desc": "OWASP Amass", "category": "🎯 SUBDOMAIN"},
    "27": {"name": "HTTPX", "packages": ["httpx", "httpx", "httpx"], "desc": "HTTP probe", "category": "🎯 SUBDOMAIN"},
    
    # OSINT Tools
    "28": {"name": "THEHARVESTER", "packages": ["theharvester", "theHarvester", "theharvester"], "desc": "Email/domain gatherer", "category": "📡 OSINT"},
    "29": {"name": "RECON-NG", "packages": ["recon-ng", "recon-ng", "recon-ng"], "desc": "Recon framework", "category": "📡 OSINT"},
    "30": {"name": "SHERLOCK", "packages": ["sherlock", "sherlock", "sherlock"], "desc": "Username search", "category": "📡 OSINT"},
    "31": {"name": "HOLEHE", "packages": ["holehe", "holehe", "holehe"], "desc": "Email OSINT", "category": "📡 OSINT"},
    "32": {"name": "WHOIS", "packages": ["whois", "whois", "whois"], "desc": "Domain lookup", "category": "📡 OSINT"},
    "33": {"name": "DNSRECON", "packages": ["dnsrecon", "dnsrecon", "dnsrecon"], "desc": "DNS enum", "category": "📡 OSINT"},
    "34": {"name": "GAU", "packages": ["gau", "gau", "gau"], "desc": "URL gatherer", "category": "📡 OSINT"},
    
    # Vulnerability Scanning
    "35": {"name": "NUCLEI", "packages": ["nuclei", "nuclei", "nuclei"], "desc": "Vulnerability scanner", "category": "🌐 VULNERABILITY"},
    "36": {"name": "KATANA", "packages": ["katana", "katana", "katana"], "desc": "Web crawler", "category": "🌐 VULNERABILITY"},
    
    # Wireless Tools
    "37": {"name": "AIRCRACK", "packages": ["aircrack-ng", "aircrack-ng", "aircrack-ng"], "desc": "WiFi security", "category": "📡 WIRELESS"},
    "38": {"name": "REAVER", "packages": ["reaver", "reaver", "reaver"], "desc": "WPS attack", "category": "📡 WIRELESS"},
    
    # Metasploit Framework
    "39": {"name": "METASPLOIT", "packages": ["metasploit-framework", "metasploit", "metasploit"], "desc": "Exploitation framework", "category": "🔍 METASPLOIT"},
    "40": {"name": "MSFVENOM", "packages": ["metasploit-framework", "metasploit", "metasploit"], "desc": "Payload generator", "category": "🔍 METASPLOIT"},
    
    # Proxy Tools
    "41": {"name": "BURPSUITE", "packages": ["burpsuite", "burpsuite", "burpsuite"], "desc": "Web proxy", "category": "🌐 PROXY"},
    "42": {"name": "ZAP", "packages": ["zaproxy", "zap", "zap"], "desc": "OWASP ZAP", "category": "🌐 PROXY"},
    
    # Windows Specific Tools (if on Windows)
    "43": {"name": "WINRM", "packages": ["winrm", "pywinrm", "winrm"], "desc": "Windows Remote Management", "category": "🪟 WINDOWS"},
    "44": {"name": "POWERSHELL", "packages": ["powershell", "powershell", "pwsh"], "desc": "PowerShell Core", "category": "🪟 WINDOWS"},
    
    # Utilities (Works everywhere)
    "45": {"name": "CURL", "packages": ["curl", "curl", "curl"], "desc": "HTTP client", "category": "🔧 UTILITIES"},
    "46": {"name": "WGET", "packages": ["wget", "wget", "wget"], "desc": "Download tool", "category": "🔧 UTILITIES"},
    "47": {"name": "GIT", "packages": ["git", "git", "git"], "desc": "Version control", "category": "🔧 UTILITIES"},
    "48": {"name": "PYTHON", "packages": ["python3", "python", "python"], "desc": "Python interpreter", "category": "🔧 UTILITIES"},
    "49": {"name": "RUBY", "packages": ["ruby", "ruby", "ruby"], "desc": "Ruby interpreter", "category": "🔧 UTILITIES"},
    "50": {"name": "PERL", "packages": ["perl", "perl", "perl"], "desc": "Perl interpreter", "category": "🔧 UTILITIES"},
    "51": {"name": "OPENSSL", "packages": ["openssl", "openssl", "openssl"], "desc": "SSL/TLS toolkit", "category": "🔧 UTILITIES"},
    "52": {"name": "GPG", "packages": ["gnupg", "gnupg", "gnupg"], "desc": "Encryption tool", "category": "🔧 UTILITIES"},
    "53": {"name": "HTTPIE", "packages": ["httpie", "httpie", "httpie"], "desc": "Modern HTTP client", "category": "🔧 UTILITIES"},
    "54": {"name": "JQ", "packages": ["jq", "jq", "jq"], "desc": "JSON processor", "category": "🔧 UTILITIES"},
    "55": {"name": "TMUX", "packages": ["tmux", "tmux", "tmux"], "desc": "Terminal multiplexer", "category": "🔧 UTILITIES"},
    "56": {"name": "HTOP", "packages": ["htop", "htop", "htop"], "desc": "Process viewer", "category": "🔧 UTILITIES"},
    
    # Additional Security Tools
    "57": {"name": "METAGOOFIL", "packages": ["metagoofil", "metagoofil", "metagoofil"], "desc": "Metadata extractor", "category": "📡 OSINT"},
    "58": {"name": "EXIFTOOL", "packages": ["exiftool", "exiftool", "exiftool"], "desc": "Metadata reader", "category": "📡 OSINT"},
    "59": {"name": "STEGHIDE", "packages": ["steghide", "steghide", "steghide"], "desc": "Steganography", "category": "🔐 CRYPTO"},
    "60": {"name": "BINWALK", "packages": ["binwalk", "binwalk", "binwalk"], "desc": "Firmware analyzer", "category": "🔍 FORENSICS"},
}

def show_all_tools():
    """Display all tools by category"""
    print(f"{BD}{Y}╔══════════════════════════════════════════════════════════════════╗{RS}")
    print(f"{BD}{Y}║              🔧 COMPLETE TOOLS DATABASE (60+ Tools) 🔧           ║{RS}")
    print(f"{BD}{Y}╚══════════════════════════════════════════════════════════════════╝{RS}")
    
    current_category = ""
    for key in sorted(TOOLS_DATABASE.keys(), key=lambda x: int(x)):
        tool = TOOLS_DATABASE[key]
        if tool['category'] != current_category:
            current_category = tool['category']
            print(f"{BD}{M}\n  {current_category}{RS}")
            print(f"{C}  ─────────────────────────────────────────────────────────────{RS}")
        
        status = f"{G}✓{RS}" if is_installed(tool['name'].lower()) else f"{R}✗{RS}"
        print(f"    {BD}{C}[{key:2}]{RS} {G}{tool['name']:<14}{RS} {status}   {W}{tool['desc']}{RS}")

def install_specific_tool():
    """Install a specific tool with loop installation"""
    tool_num = input(f"\n{C}Enter tool number to install: {RS}")
    if tool_num in TOOLS_DATABASE:
        tool = TOOLS_DATABASE[tool_num]
        if is_installed(tool['name'].lower()):
            print(f"{G}✅ {tool['name']} is already installed{RS}")
        else:
            install_with_loop(tool['name'], tool['packages'], [])
    else:
        print(f"{R}❌ Invalid tool number{RS}")
    input(f"\n{Y}Press Enter...{RS}")

def run_tool():
    """Run a tool with proper execution"""
    tool_num = input(f"\n{C}Enter tool number to run: {RS}")
    if tool_num in TOOLS_DATABASE:
        tool = TOOLS_DATABASE[tool_num]
        
        if not is_installed(tool['name'].lower()):
            print(f"{Y}⚠️ {tool['name']} not installed. Install now? (y/n){RS}")
            if input(f"{C}→ {RS}").lower() == 'y':
                install_with_loop(tool['name'], tool['packages'], [])
                if not is_installed(tool['name'].lower()):
                    print(f"{R}❌ Installation failed{RS}")
                    input(f"\n{Y}Press Enter...{RS}")
                    return
            else:
                return
        
        print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
        print(f"{G}✅ Launching {tool['name']}...{RS}")
        print(f"{Y}💡 Type 'exit' or press Ctrl+C to return to Freddy{RS}")
        print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}\n")
        
        tool_lower = tool['name'].lower()
        
        # Interactive runners for common tools
        if tool_lower == "nmap":
            while True:
                target = input(f"{BD}{C}nmap> {RS}")
                if target.lower() in ['exit', 'q']:
                    break
                if target:
                    os.system(f"nmap -sV {target}")
                    print()
        elif tool_lower == "ping":
            while True:
                target = input(f"{C}🌐 Host: {RS}")
                if target.lower() in ['exit', 'q']:
                    break
                if target:
                    if OS_TYPE == "windows":
                        os.system(f"ping -n 4 {target}")
                    else:
                        os.system(f"ping -c 4 {target}")
                    print()
        elif tool_lower == "termshark":
            os.system("termshark")
        elif tool_lower == "metasploit":
            os.system("msfconsole")
        elif tool_lower == "sqlmap":
            os.system("sqlmap -h")
            cmd = input(f"{C}sqlmap> {RS}")
            if cmd:
                os.system(f"sqlmap {cmd}")
        elif tool_lower == "gobuster":
            print(f"{Y}Example: gobuster dir -u http://example.com -w /usr/share/wordlists/dirb/common.txt{RS}")
            cmd = input(f"{C}gobuster> {RS}")
            if cmd:
                os.system(f"gobuster {cmd}")
        else:
            # Try to find and run the binary
            for binary in [tool_lower, tool_lower.replace('-', ''), tool_lower.upper()]:
                if shutil.which(binary):
                    os.system(binary)
                    break
            else:
                print(f"{Y}💡 Tool {tool['name']} is installed. Run manually with: {tool['packages'][0]}{RS}")
                cmd = input(f"{C}$ {RS}")
                if cmd:
                    os.system(cmd)
    else:
        print(f"{R}❌ Invalid tool number{RS}")
    input(f"\n{Y}Press Enter...{RS}")

def install_all_tools():
    """Install all tools with loop installation"""
    print(f"\n{Y}📦 Installing ALL tools... (This will take time){RS}")
    print(f"{R}⚠️ This will install {len(TOOLS_DATABASE)} security tools{RS}")
    confirm = input(f"{C}Continue? (y/n): {RS}")
    
    if confirm.lower() == 'y':
        for key, tool in TOOLS_DATABASE.items():
            if not is_installed(tool['name'].lower()):
                print(f"\n{BD}{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
                install_with_loop(tool['name'], tool['packages'], [])
                time.sleep(1)
        print(f"{G}✅ Installation complete!{RS}")
    input(f"\n{Y}Press Enter...{RS}")

def list_installed():
    """List all installed tools"""
    print(f"\n{BD}{G}📦 INSTALLED TOOLS:{RS}")
    print(f"{C}────────────────────────────────────────────────────────────{RS}")
    installed_count = 0
    for key, tool in TOOLS_DATABASE.items():
        if is_installed(tool['name'].lower()):
            print(f"  {G}✅{RS} {tool['name']:<14} - {tool['desc']}")
            installed_count += 1
    if installed_count == 0:
        print(f"  {Y}⚠️ No tools installed yet. Use option to install.{RS}")
    print(f"{C}────────────────────────────────────────────────────────────{RS}")
    print(f"{G}Total installed: {installed_count}/{len(TOOLS_DATABASE)}{RS}")
    input(f"\n{Y}Press Enter...{RS}")

def search_tool():
    """Search for a tool"""
    search = input(f"{C}🔍 Search tool: {RS}").lower()
    print(f"\n{BD}{G}🔍 Search Results:{RS}")
    found = False
    for key, tool in TOOLS_DATABASE.items():
        if search in tool['name'].lower() or search in tool['desc'].lower():
            status = f"{G}✓{RS}" if is_installed(tool['name'].lower()) else f"{R}✗{RS}"
            print(f"  {C}[{key}]{RS} {G}{tool['name']}{RS} {status} - {tool['desc']}")
            found = True
    if not found:
        print(f"  {Y}⚠️ No tools found{RS}")
    input(f"\n{Y}Press Enter...{RS}")

def show_tools_menu():
    """Main tools menu"""
    while True:
        show_all_tools()
        print(f"\n{BD}{Y}╔══════════════════════════════════════════════════════════════════╗{RS}")
        print(f"  {BD}{M}[1]{RS} {G}INSTALL SPECIFIC TOOL{RS}     {BD}{M}[2]{RS} {G}RUN TOOL{RS}")
        print(f"  {BD}{M}[3]{RS} {G}SEARCH TOOL{RS}              {BD}{M}[4]{RS} {G}INSTALL ALL TOOLS{RS}")
        print(f"  {BD}{M}[5]{RS} {G}LIST INSTALLED{RS}           {BD}{M}[0]{RS}  {R}BACK TO MAIN{RS}")
        print(f"{BD}{Y}╚══════════════════════════════════════════════════════════════════╝{RS}")
        
        choice = input(f"\n{BD}{C}🔧 Tools > {RS}")
        
        if choice == "0":
            break
        elif choice == "1":
            install_specific_tool()
        elif choice == "2":
            run_tool()
        elif choice == "3":
            search_tool()
        elif choice == "4":
            install_all_tools()
        elif choice == "5":
            list_installed()
        else:
            print(f"{R}❌ Invalid choice{RS}")
            time.sleep(1)

def network_utilities():
    """Working network utilities for all OS"""
    print(f"\n{BD}{C}🌐 NETWORK UTILITIES{RS}")
    print(f"{Y}1. Ping Test{RS}")
    print(f"{Y}2. Traceroute{RS}")
    print(f"{Y}3. Port Scanner{RS}")
    print(f"{Y}4. DNS Lookup{RS}")
    print(f"{Y}5. WhoIs Lookup{RS}")
    print(f"{Y}6. HTTP Headers{RS}")
    print(f"{Y}7. Network Statistics{RS}")
    
    choice = input(f"\n{C}Select (1-7): {RS}")
    
    if choice == '1':
        target = input(f"{Y}🌐 Host/IP: {RS}")
        if target:
            if OS_TYPE == "windows":
                os.system(f"ping -n 4 {target}")
            else:
                os.system(f"ping -c 4 {target}")
    elif choice == '2':
        target = input(f"{Y}🌐 Host/IP: {RS}")
        if target:
            if OS_TYPE == "windows":
                os.system(f"tracert {target}")
            else:
                if not is_installed("traceroute"):
                    install_with_loop("TRACEROUTE", ["traceroute", "traceroute"], [])
                os.system(f"traceroute {target}")
    elif choice == '3':
        target = input(f"{Y}🎯 Target IP: {RS}")
        if target:
            print(f"{Y}🔍 Scanning common ports...{RS}")
            common_ports = [21,22,23,25,53,80,110,135,139,143,443,445,993,995,1723,3306,3389,5900,8080,8443]
            for port in common_ports:
                if OS_TYPE == "windows":
                    result = os.system(f"Test-NetConnection {target} -Port {port} -WarningAction SilentlyContinue")
                else:
                    result = os.system(f"timeout 1 nc -zv {target} {port} 2>/dev/null")
                if result == 0:
                    print(f"{G}✅ Port {port} is OPEN{RS}")
                else:
                    print(f"{R}❌ Port {port} is CLOSED{RS}")
    elif choice == '4':
        domain = input(f"{Y}🌐 Domain: {RS}")
        if domain:
            os.system(f"nslookup {domain} 2>/dev/null || dig {domain} 2>/dev/null || host {domain}")
    elif choice == '5':
        domain = input(f"{Y}🌐 Domain: {RS}")
        if domain:
            if not is_installed("whois"):
                install_with_loop("WHOIS", ["whois", "whois"], [])
            os.system(f"whois {domain}")
    elif choice == '6':
        url = input(f"{Y}🌐 URL: {RS}")
        if url:
            os.system(f"curl -I {url}")
    elif choice == '7':
        if OS_TYPE == "windows":
            os.system("netstat -an")
        else:
            os.system("netstat -an 2>/dev/null | head -30 || ss -tuln | head -20")
    
    input(f"\n{Y}Press Enter...{RS}")

def system_info():
    """System information for all OS"""
    print(f"\n{BD}{C}📊 SYSTEM INFORMATION{RS}")
    print(f"{Y}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    print(f"{G}🖥️  System:{RS} {platform.system()} {platform.release()}")
    print(f"{G}🏗️  Architecture:{RS} {platform.machine()}")
    print(f"{G}🐍 Python:{RS} {platform.python_version()}")
    print(f"{G}📁 Home:{RS} {HOME}")
    
    if OS_TYPE != "windows":
        cpu = subprocess.getoutput("lscpu 2>/dev/null | grep 'Model name' | head -1 | cut -d':' -f2 | xargs")
        if cpu:
            print(f"{G}💻 CPU:{RS} {cpu[:60]}")
        mem = subprocess.getoutput("free -h 2>/dev/null | grep 'Mem:'")
        if mem:
            print(f"{G}🧠 Memory:{RS} {mem}")
        disk = subprocess.getoutput("df -h / 2>/dev/null | tail -1")
        if disk:
            print(f"{G}💾 Disk:{RS} {disk}")
    else:
        print(f"{G}💻 Windows Version:{RS} {platform.version()}")
    
    print(f"{Y}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    input(f"\n{Y}Press Enter...{RS}")

def quick_command():
    """Run any command"""
    print(f"\n{BD}{C}🚀 QUICK COMMAND EXECUTOR{RS}")
    print(f"{Y}💡 You can run ANY command here (native to your OS){RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    
    while True:
        cmd = input(f"{BD}{G}$ {RS}")
        if cmd.lower() in ['exit', 'q', 'back']:
            break
        if cmd:
            print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
            os.system(cmd)
            print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")

def clean_system():
    print(f"\n{BD}{Y}🧹 CLEANING SYSTEM{RS}")
    print(f"{C}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RS}")
    os.system("rm -rf ~/.cache/* 2>/dev/null")
    os.system("rm -rf /tmp/* 2>/dev/null")
    if OS_TYPE == "termux":
        os.system("pkg clean 2>/dev/null")
    elif OS_TYPE == "windows":
        os.system("del /q %temp%\\* 2>nul")
    else:
        os.system("sudo apt clean 2>/dev/null || sudo pacman -Sc --noconfirm 2>/dev/null || sudo dnf clean all 2>/dev/null")
    print(f"{G}✅ Cache cleared!{RS}")
    input(f"\n{Y}Press Enter...{RS}")

def rainbow():
    print(f"\n{BD}{M}🌈 RAINBOW MODE{RS}")
    colors = [R, Y, G, C, B, M]
    for i in range(50):
        line = ' '.join([f"{colors[j%6]}●{RS}" for j in range(60)])
        sys.stdout.write(f"\r{line}")
        sys.stdout.flush()
        time.sleep(0.02)
    print(f"\n{G}✨ Freddy is colorful!{RS}")
    time.sleep(1)

def show_main_menu():
    print(f"{BD}{W}╔══════════════════════════════════════════════════════════════════╗{RS}")
    print(f"{BD}{W}║                         MAIN MENU                                 ║{RS}")
    print(f"{BD}{W}╠══════════════════════════════════════════════════════════════════╣{RS}")
    print(f"{BD}{W}║{RS}  {BD}{G}1.{RS} 🔧 {C}TOOLS DATABASE{RS}      - 60+ tools with LOOP installation{RS}")
    print(f"{BD}{W}║{RS}  {BD}{G}2.{RS} 🌐 {C}NETWORK UTILS{RS}       - Ping, traceroute, port scanner{RS}")
    print(f"{BD}{W}║{RS}  {BD}{G}3.{RS} 📊 {C}SYSTEM INFO{RS}         - Hardware and OS details{RS}")
    print(f"{BD}{W}║{RS}  {BD}{G}4.{RS} 🚀 {C}QUICK COMMAND{RS}       - Run any terminal command{RS}")
    print(f"{BD}{W}║{RS}  {BD}{G}5.{RS} 🧹 {C}CLEAN SYSTEM{RS}        - Clear cache & temp{RS}")
    print(f"{BD}{W}║{RS}  {BD}{G}6.{RS} 🎨 {C}RAINBOW{RS}            - Colorful animation{RS}")
    print(f"{BD}{W}║{RS}  {BD}{R}0.{RS} {R}EXIT{RS}                 - Exit Freddy{RS}")
    print(f"{BD}{W}╚══════════════════════════════════════════════════════════════════╝{RS}")

def main():
    while True:
        print_banner()
        show_main_menu()
        choice = input(f"\n{BD}{G}🔧 Freddy > {RS}")
        
        if choice == "1":
            show_tools_menu()
        elif choice == "2":
            network_utilities()
        elif choice == "3":
            system_info()
        elif choice == "4":
            quick_command()
        elif choice == "5":
            clean_system()
        elif choice == "6":
            rainbow()
        elif choice == "0":
            print(f"\n{BD}{G}🛠️ Freddy says: I'm permanent. Run 'freddy' anytime!{RS}")
            print(f"{M}✨ 60+ tools ready for {OS_TYPE.upper()}! ✨{RS}\n")
            sys.exit(0)
        else:
            print(f"{R}❌ Invalid choice!{RS}")
            time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{BD}{Y}🛠️ Freddy is permanent. Come back anytime!{RS}\n")
        sys.exit(0)
