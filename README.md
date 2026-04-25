FTP Authentication Testing Lab (Python, Kali Linux)


📄 Description: 
This project demonstrates a controlled FTP authentication testing lab built using Python and executed in a virtualized environment (VMware + Kali Linux).
The objective of this project is to understand how weak authentication mechanisms can be identified and mitigated in network services. A multi-threaded Python script was developed to simulate repeated login attempts against an FTP server configured with vsftpd.
The experiment was conducted entirely in a safe, isolated lab environment for educational and ethical cybersecurity learning purposes only.

⚙️ Features: 
Multi-threaded connection handling using threading
Queue-based password testing for efficiency
Clean terminal output with colorama
Early exit mechanism (“kill switch”) when valid credentials are found
Timeout handling for stable network interaction

🧪 Lab Setup: 
Platform: VMware Workstation
Attacker Machine: Kali Linux
Target Service: vsftpd (FTP Server)
Network: Local private network (192.168.x.x)

🎯 Objective: 
.Understand how authentication systems behave under repeated login attempts
.Identify weaknesses such as:
-Weak password usage
-Lack of login attempt restrictions
-Misconfigured authentication modules (PAM)

🔍 Key Learning Outcomes: 
-Importance of strong password policies
-Risks of exposing FTP (port 21) without protection
-How multi-threading improves testing efficiency
-Role of proper logging and monitoring in detecting suspicious activity

🛡️ Security Insights: 
This project highlights why systems should implement:
-Strong password enforcement
-Account lockout mechanisms
-Intrusion prevention tools (e.g., Fail2Ban)
-Secure alternatives like SFTP/FTPS instead of FTP


⚠️ Disclaimer: 

This project is intended strictly for educational purposes and authorized lab environments only.
Do NOT use this code against systems without explicit permission. Unauthorized testing may be illegal and unethical.


👨‍💻 Author: 
Rudra Prakash Pattanaik
