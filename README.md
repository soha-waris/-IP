<div align="center">

# 🕵️ IP Tracker 

**A Python-based IP tracking tool made for educational purposes.**

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)
![Purpose](https://img.shields.io/badge/Purpose-Educational-orange?style=for-the-badge)

*Developed by **Soha Waris***

</div>

---

## 📖 Overview

IP Tracker Pro is an advanced command-line cybersecurity tool that lets you investigate any IP address in depth. Track geolocation, scan open ports, perform WHOIS lookups, detect VPN/proxy usage, and even track multiple IPs in bulk — all from one tool.

> ⚠️ **For educational and authorized use only. Never use on networks or IPs you don't have permission to investigate.**

---

## ✨ Features

- 🌐 **Track Any IP** — enter any IP address and get full details
- 🌍 **Geolocation** — country, city, region, ISP, timezone
- 📍 **GPS Coordinates** — latitude, longitude + Google Maps link
- 🔌 **Port Scanner** — detect open ports and running services
- 🏢 **WHOIS Lookup** — find domain/IP ownership info
- 🛡️ **VPN / Proxy Detection** — check if an IP is hiding behind a VPN
- 📋 **Bulk IP Tracking** — track hundreds of IPs from a single file
- 💾 **Auto Save Results** — output saved to a `.txt` file automatically
- 🎨 **Colorful Terminal Output** — clean and easy to read

## 📁 Project Structure

```
IP-Tracker-Advance/
│
├── main.py            → Entry point — start the program from here
├── ip_lookup.py       → Core IP geolocation logic
├── port_scanner.py    → Open port detection
├── whois_lookup.py    → Domain & IP ownership info
├── vpn_detect.py      → VPN and proxy detection
├── bulk_tracker.py    → Track multiple IPs from a file
├── utils.py           → Banner and helper functions
├── requirements.txt   → All required libraries
└── README.md          → You are here!
```

---

## 🛠️ Installation

**Step 1 — Clone the repository:**
```bash
git clone https://github.com/soha-waris/IP-Tracker.git
cd IP-Tracker
```

**Step 2 — Install dependencies:**
```bash
pip install -r requirements.txt
```

**Step 3 — Run the tool:**
```bash
python main.py
```

---

## 🚀 Usage

### 🔹 Track Any Custom IP
```bash
python main.py --ip 8.8.8.8
```

### 🔹 Bulk IP Tracking
```bash
# Create a file with one IP per line
python main.py --bulk ips.txt
```

### 🔹 Port Scanner
```bash
python main.py --ip 192.168.1.1 --ports
```

### 🔹 WHOIS Lookup
```bash
python main.py --ip 8.8.8.8 --whois
```

### 🔹 VPN / Proxy Detection
```bash
python main.py --ip 8.8.8.8 --vpn-check
```

---

## 📦 Requirements

```
colorama
requests
python-whois
ipwhois
```

Install all at once:
```bash
pip install -r requirements.txt
```

---

## ⚠️ Disclaimer

For **educational purposes** only. Use responsibly and only on authorized systems.

The developer is **not responsible** for any misuse of this tool.

---

<div align="center">

**Soha Waris**

🐙 GitHub: [soha-waris](https://github.com/soha-waris)

⭐ **If this tool helped you, give it a star on GitHub!** ⭐

</div>
