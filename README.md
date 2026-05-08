# 🛡️ File Integrity Monitor (FIM)

> A Python-based File Integrity Monitoring system designed to detect unauthorized file changes, support security operations workflows, and demonstrate practical cybersecurity engineering skills aligned with modern defensive security frameworks.

---

## 📌 Overview

This project implements a lightweight but effective **File Integrity Monitor (FIM)** using Python and SHA-256 hashing.

The monitor establishes a **known-good baseline** of files and continuously compares current file states against that baseline to identify:

- ✅ New files
- ⚠️ Modified files
- ❌ Deleted files
- 🔒 Unchanged files

The project is designed to emulate concepts used in:
- Host-Based Intrusion Detection Systems (HIDS)
- Security Operations Centers (SOC)
- Digital Forensics & Incident Response (DFIR)
- Compliance & Governance Monitoring
- Enterprise Change Detection Systems

---

# 🧠 Cybersecurity Skills Demonstrated

| Skill Area | Demonstrated Capability |
|---|---|
| Python Security Automation | Automated integrity validation |
| Defensive Security Engineering | File tamper detection |
| Security Monitoring | Change monitoring workflows |
| Cryptography | SHA-256 hashing |
| Incident Detection | Baseline deviation analysis |
| Secure Coding | Binary-safe file handling |
| Logging & Reporting | CLI + JSON + text exports |
| Digital Forensics Concepts | Artifact integrity verification |
| Detection Engineering | Monitoring logic & comparisons |
| SOC Operations | Integrity event reporting |

---

# 🏗️ Project Architecture

```text
file-integrity-monitor/
│
├── monitored_files/
│   ├── logs/
│   ├── text/
│   └── images/
│
├── src/
│   ├── hasher.py
│   ├── baseline.py
│   ├── monitor.py
│   ├── reporter.py
│   └── main.py
│
├── output/
│   └── .gitkeep
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# ⚙️ Core Components

## 🔐 `hasher.py`

Responsible for:
- SHA-256 hashing
- Binary-safe file reading
- Chunk-based memory-efficient processing

### Security Relevance
Uses cryptographic hashing to validate file integrity and detect unauthorized modification.

---

## 📦 `baseline.py`

Responsible for:
- Creating a known-good baseline
- Storing baseline metadata
- Loading baseline data

### Security Relevance
Establishes trusted file states similar to enterprise integrity monitoring systems.

---

## 🔍 `monitor.py`

Responsible for:
- Comparing current files to baseline hashes
- Detecting:
  - New files
  - Modified files
  - Deleted files
  - Unchanged files

### Security Relevance
Replicates core integrity validation workflows used in:
- SOC monitoring
- EDR/HIDS tools
- DFIR environments

---

## 📊 `reporter.py`

Responsible for:
- CLI reporting
- JSON report exports
- Text report exports

### Security Relevance
Supports:
- Incident documentation
- Evidence preservation
- Alert generation
- Audit logging

---

## 🚀 `main.py`

Responsible for:
- Running the application
- Baseline management
- Integrity checks
- User interaction

---

# 🔄 Workflow

```text
1. Create baseline
        ↓
2. Monitor files
        ↓
3. Detect changes
        ↓
4. Generate reports
        ↓
5. Investigate anomalies
```

---

# 🧪 Example Detection Scenarios

| Scenario | Detection |
|---|---|
| Attacker modifies config file | Modified |
| Malware drops payload | New |
| Logs deleted after compromise | Deleted |
| Legitimate file untouched | Unchanged |

---

# 📸 Example CLI Output

```text
File Integrity Monitor Report
========================================
Generated At: 2026-05-07T14:22:51

New Files:       1
Modified Files:  2
Deleted Files:   1
Unchanged Files: 7
Total Checked:   11

MODIFIED FILES
- text/server_config.txt

NEW FILES
- logs/suspicious.log
```

---

# 📁 Report Outputs

Reports are automatically exported to:

```text
output/
```

Formats:
- JSON
- TXT
- CLI

Example:

```text
fim_report_20260507_142251.json
fim_report_20260507_142251.txt
```

---

# 🔒 Cryptographic Integrity Validation

The project uses:

```text
SHA-256
```

Why SHA-256?
- Industry-standard cryptographic hash
- Collision-resistant
- Widely used in security tooling
- Common in DFIR workflows

---

# 🛡️ Security Framework Alignment

# 📘 NIST Cybersecurity Framework (CSF)

| Function | Mapping |
|---|---|
| Identify | Asset monitoring |
| Protect | Integrity assurance |
| Detect | Unauthorized file changes |
| Respond | Incident investigation support |
| Recover | Baseline restoration workflows |

---

# 📘 CIS Controls Mapping

| CIS Control | Relevance |
|---|---|
| CIS Control 3 | Data Protection |
| CIS Control 8 | Audit Log Management |
| CIS Control 13 | Network Monitoring & Defense |
| CIS Control 17 | Incident Response Management |

---

# 📘 NIST SP 800-53 Mapping

| Control | Description |
|---|---|
| SI-7 | Software, Firmware, and Information Integrity |
| AU-6 | Audit Review & Analysis |
| IR-4 | Incident Handling |
| CM-3 | Configuration Change Control |

---

# 🎯 CompTIA Security+ Alignment

## Domain 1.0 — General Security Concepts
- Cryptographic hashing
- Integrity validation

## Domain 2.0 — Threats, Vulnerabilities & Mitigations
- Malware detection concepts
- Persistence detection
- Unauthorized modification detection

## Domain 3.0 — Security Architecture
- Defensive monitoring systems
- Integrity assurance mechanisms

## Domain 4.0 — Security Operations
- Log analysis
- Incident detection
- Monitoring workflows
- Reporting

## Domain 5.0 — Security Program Management
- Audit support
- Compliance visibility

---

# 🎯 CompTIA CySA+ Alignment

| CySA+ Skill Area | Demonstrated |
|---|---|
| Threat Detection | ✅ |
| Log Monitoring | ✅ |
| Security Automation | ✅ |
| Incident Response | ✅ |
| Vulnerability Identification | ✅ |
| Security Tooling | ✅ |
| Detection Engineering | ✅ |
| DFIR Concepts | ✅ |

---

# 🧠 Real-World Enterprise Relevance

This project demonstrates concepts used by:
- Tripwire
- OSSEC
- Wazuh
- CrowdStrike
- Microsoft Defender
- Splunk monitoring pipelines

---

# 💻 Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core language |
| hashlib | SHA-256 hashing |
| pathlib | File handling |
| json | Report exports |
| datetime | Timestamping |

---

# 🚀 Running the Project

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/file-integrity-monitor.git
cd file-integrity-monitor
```

---

## 2️⃣ Run the Application

```bash
python src/main.py
```

---

# 🧪 Suggested Testing

## Test Modified Detection

Edit:

```text
server_config.txt
```

Then rerun integrity checks.

---

## Test New File Detection

Add:

```text
malware.exe
```

to monitored files.

---

## Test Deleted Detection

Delete:

```text
auth.log
```

and rerun the monitor.

---

Developed as a cybersecurity portfolio project focused on:
- Defensive security engineering
- Security monitoring
- Incident detection
- Security automation


