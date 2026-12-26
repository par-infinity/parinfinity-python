"""Check that a webhook request really comes from PAR Infinity. Handwritten; not changed by regenerating."""
import hashlib
import hmac
import time


def verify(secret, headers, raw_body, tolerance=300):
    """True when the signature is right and the request is at most `tolerance` seconds old.

    secret: the signing secret shown once in Utilities > Webhooks. raw_body: the body as received (bytes), before
    parsing JSON. Events can be delivered more than once: ignore an `event_id` you already processed.
    """
    if not secret:
        raise ValueError("secret is required")
    found = {str(k).lower(): str(v) for k, v in headers.items()}
    timestamp = found.get("x-webhook-timestamp", "")
    signature = found.get("x-webhook-signature", "")
    if not (timestamp.isascii() and timestamp.isdigit() and signature):
        return False
    if abs(time.time() - int(timestamp)) > tolerance:
        return False
    body = raw_body.encode() if isinstance(raw_body, str) else raw_body
    expected = "sha256=" + hmac.new(secret.encode(), timestamp.encode() + b"." + body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected.encode(), signature.encode())
