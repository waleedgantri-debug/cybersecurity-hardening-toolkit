# 🛡️ Linux Cybersecurity & System Hardening Toolkit

An enterprise-ready automated security baseline enforcement and compliance scanner for Linux distributions (Debian/Ubuntu/RHEL). Designed to align production infrastructure with **CIS (Center for Internet Security) Benchmarks** and DevSecOps best practices.

Engineered by **[Waleed Algantri](https://github.com/waleedgantri-debug)** — Systems & Cybersecurity Specialist (6+ Years Experience).

---

## 🎯 Key Capabilities

- 🔒 **SSH Daemon Hardening**:
  - Enforces protocol 2, disables root login (), enforces public-key authentication, disables empty passwords, and restricts ciphers to modern AEAD suites (chacha20-poly1305, aes256-gcm).
- 🛡️ **Kernel & Network Parameter Hardening ()**:
  - Disables IP source routing, ICMP redirects, and IP forwarding.
  - Mitigates SYN flood denial-of-service via .
  - Enables reverse path filtering () to prevent IP spoofing attacks.
- 🧱 **Automated Firewall & Intrusion Prevention**:
  - Pre-configures UFW / iptables default deny incoming policy with strict egress rules.
  - Automatically provisions Fail2Ban jail templates to mitigate brute-force attacks.
- 📊 **Security Baseline Compliance Auditor**:
  - Python audit engine checking file permissions (, , ), lingering open ports, and inactive user accounts.

---

## 📂 Repository Structure



---

## ⚡ Quick Execution

### 1. Run the System Audit (Read-Only)


### 2. Apply Hardening Configuration


---

## 👨‍💻 Author

**Waleed Algantri**
- GitHub: [@waleedgantri-debug](https://github.com/waleedgantri-debug)
- Email: [waleedgantri@gmail.com](mailto:waleedgantri@gmail.com)
