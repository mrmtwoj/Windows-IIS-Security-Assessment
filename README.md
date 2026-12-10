
# ACYBER.IR - Windows IIS Security Assessment

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Windows-blue?logo=windows" />
  <img src="https://img.shields.io/badge/Language-Python-yellow?logo=python" />
  <img src="https://img.shields.io/badge/PowerShell-Integrated-blue?logo=powershell" />
  <img src="https://img.shields.io/badge/Focus-IIS%20Security-red" />
</p>

<p align="center">
  <b>Windows IIS Security Assessment Tool</b>
  <br>
  Security inventory and preliminary vulnerability assessment
  for Microsoft IIS environments.
</p>

---

## About

**ACYBER.IR** is a Python-based Windows security assessment tool
designed to collect system information and inspect security-related
configurations on Windows Server environments running Microsoft IIS.

The tool uses PowerShell to gather system information and presents
the results in a structured console report.

It focuses on two reported IIS-related vulnerabilities:

- **NemesIIS** - CVE-2026-142748
- **IIS2Bleed** - CVE-2026-145705

The current version performs local security inventory checks.
It does not execute exploits or confirm vulnerability status
through active exploitation.

## Features

- Windows operating system identification
- Windows version and build detection
- IIS service status inspection
- .NET Framework System.Web.dll version inventory
- Windows security update inventory
- HTTP/2 configuration inspection
- Pending reboot detection
- Preliminary security assessment
- PowerShell-based system information collection

## Vulnerabilities Covered

| Vulnerability | CVE | Component |
|---|---|---|
| NemesIIS | CVE-2026-142748 | ASP.NET / .NET Framework |
| IIS2Bleed | CVE-2026-145705 | Windows HTTP.sys |

**Important:** Detection of installed updates alone does not
prove that a specific vulnerability has been remediated.
The relevant KB identifiers and fixed component builds must
be verified against Microsoft's official security advisories.

## Requirements

- Windows 10 / Windows 11 or Windows Server
- Python 3.9+
- Windows PowerShell
- Appropriate permissions to inspect system information

Administrator privileges are recommended.

## Installation

Clone the repository:

```bash
git clone https://github.com/mrmtwoj/Windows-IIS-Security-Assessment.git
```

Enter the project directory:

```bash
cd Windows-IIS-Security-Assessment
```

No additional Python packages are required.

## Usage

Run the assessment tool:

```powershell
python iis_security_check.py
```

The tool collects available system information and displays
a security assessment report in the terminal.

## Assessment Information

The tool reports:

| Check | Description |
|---|---|
| Operating System | Windows edition |
| Windows Build | OS build number |
| IIS Service | IIS service status |
| .NET Framework | System.Web.dll file versions |
| Security Updates | Updates detected by Get-HotFix |
| HTTP/2 | Relevant HTTP.sys configuration values |
| Reboot Status | Pending reboot indicators |

## Limitations

This release is an initial inventory and assessment tool.

It does not currently:

- Perform remote server scanning.
- Execute vulnerability proof-of-concept code.
- Confirm exploitability of either CVE.
- Verify every applicable Microsoft security update.
- Perform HTTP/2 or HTTP/3 exploit testing.
- Guarantee that a server is secure or fully patched.

A missing update in Get-HotFix does not necessarily mean
that the update is absent. Some servicing updates may not
appear in that inventory.

## Security Recommendations

1. Install the applicable Microsoft security updates.
2. Verify the fixed Windows and .NET Framework builds.
3. Investigate potentially compromised IIS servers.
4. Review unexpected web files and suspicious worker processes.
5. Rotate exposed credentials and cryptographic keys.
6. Reassess the server after patch installation.

## Official References

- Microsoft Security Response Center:
  https://msrc.microsoft.com/

- Windows Server Security:
  https://learn.microsoft.com/en-us/windows-server/

- .NET Framework Documentation:
  https://learn.microsoft.com/en-us/dotnet/framework/

## Author

**mrmtwoj.ir**

GitHub:
https://github.com/mrmtwoj

Website:
https://ACYBER.IR

## Disclaimer

This project is intended for authorized defensive security
assessment, system inventory, and educational purposes.

Only run security assessments on systems you own or have
explicit permission to assess.

The author is not responsible for misuse or unauthorized
deployment of this software.

---

<p align="center">
  <b>ACYBER.IR</b>
  <br>
  Windows Security | IIS Assessment | Defensive Research
  <br><br>
  Developed by <b>mrmtwoj.ir</b>
</p>
