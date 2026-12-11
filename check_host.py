import subprocess
import sys

def parse_time(output):
    if not output:
        return None

    for line in output.splitlines():
        if "time=" in line:
            value = line.split("time=", 1)[1].split()[0]
            return float(value.removesuffix("ms"))
    return None


def check_host(host):
    #Run ping command
    result = subprocess.run(
        ["ping", "-c","1","-W", "2", host], 
 
    #Check returned code
    capture_output=True, 
    text=True
    )

    #If fine get the time

    #Return something caller can use
    print(result.returncode, result.stdout, result.stderr)

def main():
    if len(sys.argv) != 2:
        print("Usage: python check_host <host>")
        sys.exit(2)

    host = sys.argv[1]
    print(host)
    check_host(host)

if __name__ == "__main__":
    main()