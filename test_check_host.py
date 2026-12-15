from check_host import parse_time

GOOD = """PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.
64 bytes from 8.8.8.8: icmp_seq=1 ttl=117 time=14.2 ms

--- 8.8.8.8 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
"""

NO_REPLY = """PING 10.255.255.1 (10.255.255.1) 56(84) bytes of data.

--- 10.255.255.1 ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
"""

def test_reply_returns_time():
    result = parse_time(GOOD)
    assert result == 14.3

def test_no_reply_returns_none():
    result = parse_time(NO_REPLY)
    assert result is None

def test_empty_text_returns_none():
    result = parse_time("")
    assert result is None