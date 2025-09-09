
"""Wi-Fi auto-connect helper for Windows using netsh.
Usage:
  python wifi_autoconnect.py --ssid <SSID> --profile <ProfileName>
Notes:
  - The profile must exist (you can export/import wifi profiles using netsh).
  - Running netsh to modify system state may require admin privileges.
"""
import subprocess
import argparse
import shlex

def run(cmd):
    print('> ' + cmd)
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(res.stdout)
    if res.stderr:
        print('ERR:', res.stderr)

def connect_ssid(ssid, profile=None):
    # prefer using profile name if provided
    if profile:
        cmd = f'netsh wlan connect name="{profile}" ssid="{ssid}"'
    else:
        cmd = f'netsh wlan connect ssid="{ssid}"'
    run(cmd)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--ssid', required=True)
    parser.add_argument('--profile', required=False)
    args = parser.parse_args()
    connect_ssid(args.ssid, args.profile)
