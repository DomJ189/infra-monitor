import subprocess
import sys

#Takes the output from the ping, splits the text and returns the time in milliseconds or none
def parse_time(output):
    if not output:
        return None

    for line in output.splitlines():
        if "time=" in line:
            value = line.split("time=", 1)[1].split()[0]
            return float(value)
    return None

#Run ping command and check returned code
def check_host(host):
    result = subprocess.run(
        ["ping", "-c","1","-W", "2", host], 
        capture_output=True, 
        text=True
    )

#Return something caller can use
    if result.returncode == 0:
        return True, parse_time(result.stdout)
    return False, None

def main():
    if len(sys.argv) != 2:
        print("Usage: python check_host.py <host>")
        sys.exit(2)

    host = sys.argv[1]
    ok, ms = check_host(host)
    if ok:
        print(f"UP {host} {ms} ms")
        sys.exit(0)
    print(f"DOWN {host}")
    sys.exit(1)

if __name__ == "__main__":
    main()