"""The cases all languages share, against testing/fake_api.py (started by ../test.sh)."""
import json, time, urllib.request
import pytest
from parinfinity import client as c
from parinfinity.exceptions import ApiException

API, RUN = "http://127.0.0.1:8099", "py%d" % time.time_ns()
try: urllib.request.urlopen(API + "/_ops", timeout=1)
except OSError: pytest.skip("fake API not running: use ../test.sh", allow_module_level=True)

def make(s, **o): return c.Client("test-key", host=f"{API}/{RUN}/{s}/api/v1", **o)
def calls(s): return json.load(urllib.request.urlopen(f"{API}/{RUN}/{s}/_calls"))
def send(cl): return cl.sms.send(to="12025550123", message="Hi", bind_name="b")

def test_dead_reused_connection():
    cl = make("reused-drop"); assert send(cl).origination_message_id.actual_instance == "acba1293an"
    with pytest.raises(c.ResultUnknown): send(cl)
    assert len(calls("reused-drop")) == 2

def test_redirect_is_not_followed():
    with pytest.raises(ApiException) as e: make("redirect").balance()
    assert e.value.status == 302 and calls("stolen") == []

def test_upload_is_repeated_whole_after_429():
    make("limited").ai.create_transcription(("a.mp3", b"file-content"), "your-model", idempotency_key="order-1042-summary")

def test_bundle_category_id_is_not_a_uuid():
    package = make("ok").numbers.inbound_packages().data[0]
    assert package.categories[0].category_id == "fc817204-79ee-4af1-b69c-1eccd8ec3935__starter"
