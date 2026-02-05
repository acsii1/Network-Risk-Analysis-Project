Network Risk Analysis Project

1. Project Description

This is a student project demonstrating a complete workflow for network risk analysis.

Important Note:
Note: Large data files are stored using Git LFS. Download them locally to view the full content.
The dataset contains captured network traffic used for analysis and validation.

--------------------------------------------------

2. Project Overview 🧠

This project demonstrates a complete network risk analysis workflow using multiple cybersecurity tools to detect, analyze, and validate suspicious network activities.
The goal is to simulate reconnaissance and scanning behavior, analyze the resulting traffic, and confirm potential risks using industry-standard security tools.

--------------------------------------------------

3. Tools and Methodology 🛠

3.1 Advanced IP Scanner – Network Discovery  
Purpose:
Identify all active devices within the local network.

Findings:
- Active hosts on the network  
- IP addresses and basic device information  

Why it matters:
Network discovery is the first phase of reconnaissance and may indicate unauthorized scanning activity.

--------------------------------------------------

3.2 Nmap – Port and Service Scanning  
Purpose:
Identify open ports and exposed services that may pose security risks.

Findings:
- Open TCP ports  
- Running services and versions  
- Potentially vulnerable exposed services  

Why it matters:
Open ports increase the attack surface and are commonly targeted by attackers.

--------------------------------------------------

3.3 Wireshark – Suspicious Traffic Analysis  
Purpose:
Capture and analyze network traffic at the packet level.

Findings:
- ICMP traffic (ping and host discovery)  
- TCP SYN packets (port scanning behavior)  
- DNS and UDP traffic related to network discovery  

Why it matters:
Packet-level analysis helps confirm abnormal behavior and understand how scanning activity appears on the network.

--------------------------------------------------

3.4 Python Analysis (Visual Studio Code) 🐍  
Purpose:
Analyze captured network traffic programmatically using Python within Visual Studio Code (VS Code) to extract statistics and patterns.

Analysis Performed:
- Total number of captured packets  
- Packet size distribution  
- Protocol frequency (TCP, UDP, ICMP, Raw, etc.)

Why it matters:
Using Python in VS Code enables repeatable, structured, and automated analysis, transforming raw traffic data into actionable insights.

--------------------------------------------------

3.5 Snort (IDS) – Attack Confirmation 🚨  
Purpose:
Validate suspicious activities using an Intrusion Detection System.

Findings:
- Network scanning attempts  
- UPnP-related alerts  
- Reconnaissance behavior detections  

Why it matters:
Snort confirms that the observed behavior matches known attack signatures, validating the presence of real security risks.

--------------------------------------------------

4. Correlation and Validation 🔍

The project correlates results across all tools:
- Advanced IP Scanner & Nmap → Initiate reconnaissance  
- Wireshark → Capture raw network traffic  
- Python (VS Code) → Perform statistical traffic analysis  
- Snort → Confirm malicious or suspicious behavior  

This correlation demonstrates a clear understanding of the network attack lifecycle.
