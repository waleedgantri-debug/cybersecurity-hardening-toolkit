#!/usr/bin/env python3
"""
Linux Security Compliance & Baseline Auditor
Author: Waleed Algantri (Senior Systems & Cybersec Engineer)
"""

import os
import stat
import sys
import json
from datetime import datetime

class SecurityAuditor:
    def __init__(self):
        self.findings = []
        self.score = 100

    def check_file_permissions(self, path, max_octal_perm, expected_uid=0):
        if not os.path.exists(path):
            return
        st = os.stat(path)
        actual_perm = oct(stat.S_IMODE(st.st_mode))
        if st.st_uid != expected_uid:
            self.findings.append({
                "severity": "HIGH",
                "target": path,
                "issue": f"Owner UID is {st.st_uid}, expected {expected_uid}"
            })
            self.score -= 10
        if actual_perm > max_octal_perm:
            self.findings.append({
                "severity": "MEDIUM",
                "target": path,
                "issue": f"Permissions {actual_perm} exceed safe threshold {max_octal_perm}"
            })
            self.score -= 5

    def run_checks(self):
        self.check_file_permissions("/etc/shadow", "0o600")
        self.check_file_permissions("/etc/gshadow", "0o600")
        self.check_file_permissions("/etc/passwd", "0o644")
        self.check_file_permissions("/etc/group", "0o644")
        
        # Check ASLR status
        aslr_path = "/proc/sys/kernel/randomize_va_space"
        if os.path.exists(aslr_path):
            with open(aslr_path, "r") as f:
                val = f.read().strip()
                if val != "2":
                    self.findings.append({
                        "severity": "CRITICAL",
                        "target": "ASLR",
                        "issue": "Address Space Layout Randomization is not set to full (2)"
                    })
                    self.score -= 20

    def generate_report(self):
        return {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "compliance_score": max(0, self.score),
            "status": "PASSED" if self.score >= 80 else "NEEDS_HARDENING",
            "findings_count": len(self.findings),
            "findings": self.findings
        }

if __name__ == "__main__":
    auditor = SecurityAuditor()
    auditor.run_checks()
    print(json.dumps(auditor.generate_report(), indent=2))
