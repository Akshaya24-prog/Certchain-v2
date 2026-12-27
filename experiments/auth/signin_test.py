from getpass import getpass

import httpx
import jwt

ref = input("Project ref: ").strip()
key = input("Publishable (or anon) key: ").strip()
password = getpass("Fake user password (stays hidden): ")
base = f"https://{ref}.supabase.co/auth/v1"

reply = httpx.post(
    f"{base}/token?grant_type=password",
    headers={"apikey": key},
    json={"email": "spike@example.com", "password": password},
)
if reply.status_code != 200:
    raise SystemExit(f"Sign-in failed: {reply.status_code}")
token = reply.json()["access_token"]
print("Algorithm:", jwt.get_unverified_header(token)["alg"])

jwks = jwt.PyJWKClient(f"{base}/.well-known/jwks.json")


def check(value):
    signing_key = jwks.get_signing_key_from_jwt(value)
    return jwt.decode(
        value, signing_key.key, algorithms=["ES256", "RS256"],
        audience="authenticated", issuer=base,
    )


claims = check(token)
print("Real token accepted:", claims["email"])

head, body, sig = token.split(".")
sig = sig[:10] + ("A" if sig[10] != "A" else "B") + sig[11:]
try:
    check(f"{head}.{body}.{sig}")
    print("RESULT: NO (tampered token was accepted)")
except jwt.InvalidSignatureError:
    print("Tampered token rejected")
    print("RESULT: YES")