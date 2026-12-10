
import subprocess
import json
import platform
import sys


# =====================================================
#                    ACYBER.IR
# =====================================================

def show_banner():
    print(r"""
     █████╗  ██████╗██╗   ██╗██████╗ ███████╗██████╗
    ██╔══██╗██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗
    ███████║██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝
    ██╔══██║██║       ╚██╔╝  ██╔══██╗██╔══██╗██╔══██╗
    ██║  ██║╚██████╗   ██║   ██████╔╝███████║██║  ██║
    ╚═╝  ╚═╝ ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝

                    ACYBER.IR
    -------------------------------------------------
             WINDOWS IIS SECURITY ASSESSMENT
    -------------------------------------------------
             Author : mrmtwoj.ir
             GitHub : https://github.com/mrmtwoj
    -------------------------------------------------
             NemesIIS | IIS2Bleed
             CVE-2026-142748
             CVE-2026-145705
    -------------------------------------------------
    """)


# =====================================================
#                 PLATFORM VALIDATION
# =====================================================

if platform.system() != "Windows":
    print("[ERROR] This script must run on Windows.")
    sys.exit(1)


# =====================================================
#                 POWERSHELL SCRIPT
# =====================================================

PS_SCRIPT = r'''
$ErrorActionPreference = "Stop"

try {

    $os = Get-CimInstance Win32_OperatingSystem

    $iis = Get-Service W3SVC -ErrorAction SilentlyContinue

    $hotfixes = @(
        Get-HotFix |
        Where-Object {
            $_.InstalledOn -ge [datetime]"2026-12-08"
        } |
        Select-Object HotFixID, InstalledOn
    )

    $files = @(
        "$env:WINDIR\Microsoft.NET\Framework\v4.0.30319\System.Web.dll",
        "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\System.Web.dll",
        "$env:WINDIR\Microsoft.NET\Framework\v2.0.50727\System.Web.dll",
        "$env:WINDIR\Microsoft.NET\Framework64\v2.0.50727\System.Web.dll"
    )

    $dotnet = @(
        foreach ($file in $files) {
            if (Test-Path $file) {

                $f = Get-Item $file

                [PSCustomObject]@{
                    Path = $file
                    Version = $f.VersionInfo.FileVersion
                }
            }
        }
    )

    $reboot = (
        (Test-Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending") -or
        (Test-Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired")
    )

    $h2 = Get-ItemProperty `
        "HKLM:\SYSTEM\CurrentControlSet\Services\HTTP\Parameters" `
        -Name EnableHttp2Tls,EnableHttp2Cleartext `
        -ErrorAction SilentlyContinue

    $result = [PSCustomObject]@{

        OS = $os.Caption
        Version = $os.Version
        Build = $os.BuildNumber

        IIS = if ($iis) {
            $iis.Status.ToString()
        } else {
            "Not installed"
        }

        Hotfixes = $hotfixes
        DotNetFiles = $dotnet

        RebootPending = $reboot

        HTTP2_TLS = $h2.EnableHttp2Tls
        HTTP2_Cleartext = $h2.EnableHttp2Cleartext
    }

    $result | ConvertTo-Json -Depth 5 -Compress

}
catch {
    Write-Error $_
    exit 1
}
'''


# =====================================================
#                 RUN POWERSHELL
# =====================================================

def run_powershell():

    command = [
        "powershell.exe",
        "-NoProfile",
        "-NonInteractive",
        "-ExecutionPolicy", "Bypass",
        "-Command", PS_SCRIPT
    ]

    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode != 0:

            print("\n[ERROR] PowerShell execution failed")
            print(result.stderr)

            sys.exit(1)

        return json.loads(result.stdout)

    except subprocess.TimeoutExpired:

        print("[ERROR] PowerShell execution timed out.")
        sys.exit(1)

    except json.JSONDecodeError:

        print("[ERROR] Could not parse PowerShell output")
        print(result.stdout)
        print(result.stderr)

        sys.exit(1)


# =====================================================
#                 SECURITY REPORT
# =====================================================

def main():

    show_banner()

    print("[*] Starting IIS security assessment...\n")

    data = run_powershell()

    print("\n" + "=" * 60)
    print("          WINDOWS IIS SECURITY ASSESSMENT")
    print("=" * 60)

    print(f"\nOperating System : {data['OS']}")
    print(f"Windows Version  : {data['Version']}")
    print(f"Windows Build    : {data['Build']}")
    print(f"IIS Service      : {data['IIS']}")

    # -------------------------------------------------
    # .NET FRAMEWORK
    # -------------------------------------------------

    print("\n[.NET FRAMEWORK]")

    if data["DotNetFiles"]:

        for item in data["DotNetFiles"]:

            print(f"File    : {item['Path']}")
            print(f"Version : {item['Version']}\n")

    else:

        print("No System.Web.dll files detected.")

    # -------------------------------------------------
    # SECURITY UPDATES
    # -------------------------------------------------

    print("[WINDOWS SECURITY UPDATES]")

    hotfixes = data["Hotfixes"]

    if hotfixes:

        for patch in hotfixes:

            print(
                f"KB: {patch['HotFixID']} | "
                f"Date: {patch['InstalledOn']}"
            )

    else:

        print(
            "No updates from December 8, 2026 "
            "onward found by Get-HotFix."
        )

    # -------------------------------------------------
    # HTTP CONFIGURATION
    # -------------------------------------------------

    print("\n[HTTP PROTOCOL CONFIGURATION]")

    print(f"HTTP/2 TLS       : {data['HTTP2_TLS']}")
    print(f"HTTP/2 Cleartext : {data['HTTP2_Cleartext']}")

    # -------------------------------------------------
    # REBOOT STATUS
    # -------------------------------------------------

    print("\n[REBOOT STATUS]")

    print(f"Reboot Pending   : {data['RebootPending']}")

    # -------------------------------------------------
    # FINAL ASSESSMENT
    # -------------------------------------------------

    print("\n" + "=" * 60)
    print("                    ASSESSMENT")
    print("=" * 60)

    if data["IIS"] == "Not installed":

        print("[INFO] IIS service not detected.")

    if not hotfixes:

        print("[REVIEW] December security updates need verification.")

    else:

        print("[INFO] December updates detected.")
        print("[REVIEW] Verify exact applicable KB and fixed build.")

    if data["RebootPending"]:

        print("[WARNING] A pending reboot was detected.")

    print("\nNemesIIS: NOT YET CONFIRMED PATCHED")
    print("IIS2Bleed: NOT YET CONFIRMED PATCHED")

    print("\nThis is an inventory check, not a vulnerability exploit test.")

    print("Verify fixed builds against Microsoft's security advisories.")

    print("\n" + "=" * 60)

    print(" ACYBER.IR | Author: mrmtwoj.ir")
    print(" GitHub: https://github.com/mrmtwoj")

    print("=" * 60)


# =====================================================
#                 PROGRAM ENTRY POINT
# =====================================================

if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:

        print("\n[!] Scan interrupted by user.")

    except Exception as error:

        print(f"\n[ERROR] {error}")
