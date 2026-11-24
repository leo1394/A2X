"""Read authenticated agent identity over an SSH or local stdio launcher."""
import getpass
import json
import subprocess
import sys


def discover(reader, writer, get_code):
    seq = 0

    def call(method, params):
        nonlocal seq
        seq += 1
        print(json.dumps(dict(jsonrpc="2.0", id=seq, method=method, params=params)), file=writer, flush=True)
        line = reader.readline(1048577)
        if not line.endswith("\n") or len(line) > 1048576:
            raise ValueError("Incomplete or oversized response")
        response = json.loads(line)
        if response.get("jsonrpc") != "2.0" or response.get("id") != seq or "error" in response:
            raise ValueError(f"{method} failed")
        return response["result"]

    caps = call("initialize", {"version": 1, "tools": []})
    if caps.get("version") != 1:
        raise ValueError("Incompatible wire version")
    if caps.get("mfaRequired"):
        call("auth.verify", {"code": get_code()})
    info = call("agent.info", {})
    if not info.get("instanceId") or not info.get("type"):
        raise ValueError("Missing authenticated identity")
    return info


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: discover.py LAUNCHER [ARG ...]")
    with subprocess.Popen(sys.argv[1:], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          encoding="utf-8") as proc:
        try:
            print(json.dumps(discover(proc.stdout, proc.stdin, lambda: getpass.getpass("MFA code: "))))
        finally:
            proc.stdin.close()
            proc.terminate()
