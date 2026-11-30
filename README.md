# 🌍 Muse Country Checker

A lightweight tool designed to evaluate network compatibility with Muse using IP intelligence, geographical data, and connection classification.

The project analyzes your public IP address and checks whether your connection meets the configured regional requirements.

## ✨ Features

- 🌐 Automatic Public IP Detection
- 📍 IP Geolocation (Country & City)
- 🛡️ VPN and Proxy Detection
- 🖥️ Datacenter / Hosting Detection
- 🔍 Multiple IP Intelligence Sources
- 🎯 Custom IP Address Lookup
- 🌎 Manual Country Verification
- ⚡ Lightweight and Fast Execution
- 📦 Zero External Python Dependencies

## 🔎 Detection Sources

The tool uses two external IP intelligence providers:

- [IP-API](https://ip-api.com/)
- [ProxyCheck](https://proxycheck.io/)

Both services provide information that helps classify IP addresses and identify potentially restricted network connections.

## 🌎 Configured Supported Regions

The current source code includes the following countries:

| Country | Code |
|---|---|
| 🇺🇸 United States | US |
| 🇨🇦 Canada | CA |
| 🇯🇵 Japan | JP |
| 🇸🇬 Singapore | SG |

*Note: The supported region list is configurable and may not reflect the latest Muse availability.*

## ⚙️ Requirements

- Python 3.8 or newer
- Active internet connection

No additional Python packages are required.

## 📥 Installation

Clone the repository:

```bash
git clone https://github.com/mado3ein/Muse-Country-Checker.git
```

Navigate to the project directory:

```bash
cd Muse-Country-Checker
```

## 🚀 Usage

### Check your current IP

```bash
python3 muse-country-check.py
```

### Check a specific IP address

```bash
python3 muse-country-check.py 1.2.3.4
```

### Manual country lookup

If automatic IP detection fails, you can enter a country name or country code.

Examples:

```text
US
CA
JP
SG
Iran
Japan
Canada
```

## 📊 How It Works

1. Retrieves public IP information.
2. Identifies the geographical location.
3. Checks available VPN and Proxy indicators.
4. Evaluates hosting and datacenter classifications.
5. Compares the detected country against the configured region list.
6. Displays a final connection assessment.

## ⚠️ Recommendations & Accuracy Notice

### Residential IP Recommended

For better compatibility with Muse, using a clean residential IP address is recommended instead of VPN, Proxy, or Datacenter connections.

### Detection Limitations

This project relies on external IP intelligence databases. These databases may produce inaccurate results, including false positives and false negatives.

### No Accuracy Guarantee

The detected connection type is an estimate, not a definitive classification. A connection marked as residential is not necessarily a genuine residential connection.

### Manual Verification

Always verify your actual eligibility directly through Muse. A positive result from this tool does not guarantee successful registration or access.

## 🔒 Privacy

- No local database is used.
- No API key is required.
- IP lookup requests are sent to external providers.
- External providers may process your IP address according to their own privacy policies.

## ⚠️ Disclaimer

This is an independent, community-developed project.

It is not affiliated with, endorsed by, or officially connected to Meta or Muse.

This tool is provided for informational and educational purposes only. The developer is not responsible for inaccurate results, service availability changes, or decisions made based on its output.

## 👨‍💻 Developer

**Created by [@iMoh4mm4D](https://github.com/mado3ein)**

## 📢 Connect With Me

Follow my Telegram channel for projects, updates, and technical content:

[![Telegram](https://img.shields.io/badge/Telegram-DevMado3ein-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/DevMado3ein)

[![GitHub](https://img.shields.io/badge/GitHub-mado3ein-181717?style=for-the-badge&logo=github)](https://github.com/mado3ein)

---

<p align="center">
  Built with Python 🐍
  <br>
  Made by @iMoh4mm4D
</p>
