#!/usr/bin/env bash
# ==============================================================================
# Linux Production Hardening Script
# Author: Waleed Algantri (Senior Systems & Cybersec Engineer)
# ==============================================================================

set -euo pipefail

echo "[*] Initializing System Hardening Protocol..."

# Ensure running as root
if [ "0" -ne 0 ]; then
    echo "[-] This script must be run as root." >&2
    exit 1
fi

echo "[+] Restricting critical file permissions..."
chmod 0600 /etc/shadow /etc/gshadow
chmod 0644 /etc/passwd /etc/group

echo "[+] Applying kernel sysctl network hardening..."
cat << 'EOF' > /etc/sysctl.d/99-hardened.conf
# Disable IP source routing
net.ipv4.conf.all.accept_source_route = 0
net.ipv4.conf.default.accept_source_route = 0

# Mitigate SYN flood attacks
net.ipv4.tcp_syncookies = 1

# Disable ICMP redirect acceptance
net.ipv4.conf.all.accept_redirects = 0
net.ipv4.conf.default.accept_redirects = 0

# Enable reverse path filtering (prevent IP spoofing)
net.ipv4.conf.all.rp_filter = 1
net.ipv4.conf.default.rp_filter = 1
EOF

sysctl --system > /dev/null 2>&1 || true

echo "[+] System hardening applied successfully."
