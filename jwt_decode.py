import argparse, base64, json, sys

def b64_decode(s):
    s += "=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s)

def decode_jwt(token):
    parts = token.split(".")
    if len(parts) < 2: return None, None
    header = json.loads(b64_decode(parts[0]))
    payload = json.loads(b64_decode(parts[1]))
    return header, payload

def main():
    p = argparse.ArgumentParser(description="JWT decoder")
    p.add_argument("token", nargs="?")
    p.add_argument("--compact", action="store_true")
    args = p.parse_args()
    token = args.token or sys.stdin.read().strip()
    header, payload = decode_jwt(token)
    if header is None:
        print("Invalid JWT"); return
    indent = None if args.compact else 2
    print("=== Header ===")
    print(json.dumps(header, indent=indent))
    print("=== Payload ===")
    print(json.dumps(payload, indent=indent))
    if "exp" in payload:
        import datetime
        exp = datetime.datetime.utcfromtimestamp(payload["exp"])
        now = datetime.datetime.utcnow()
        status = "EXPIRED" if now > exp else "valid"
        print(f"\nExpiry: {exp.isoformat()}Z ({status})")

if __name__ == "__main__":
    main()
