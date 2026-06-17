import urllib.request

SERVICES = {
    "scoreboard": "http://localhost:8000/health",
    "registration": "http://localhost:8001/health",
}

for name, url in SERVICES.items():
    try:
        code = urllib.request.urlopen(url, timeout=3).status
        print(f"[+] {name}: {code}")
    except Exception as exc:
        print(f"[-] {name}: DOWN ({exc})")

if __name__ == "__main__":
    print("health check finished")
