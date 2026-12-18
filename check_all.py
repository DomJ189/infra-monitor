from check_host import check_host
from storage import init_db, save_result

def main():
    init_db()
    with open("hosts.txt")as f:
        up = 0
        down = 0
        for line in f:
            host = line.strip()
            if host:
                ok, ms = check_host(host)
                save_result(host, ok, ms)
                if ok:
                    up += 1
                    print(f"UP {host} {ms} ms")
                else:
                    down += 1
                    print(f"DOWN {host}")
        print(f"{up} up, {down} down")

if __name__ == "__main__":
    main()