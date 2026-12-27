import hashlib, hmac, json, socket, time
import pytest
from parinfinity import client as c, webhooks
from parinfinity.exceptions import ApiException, NotFoundException, UnauthorizedException
from parinfinity.models import (ChatCompletionRequest, ChatContentPart, ChatContentPartImageUrl, ChatMessage,
                                OpenAIChatRequest)
from server import KEY, Server

SENT = {"json": {"status": "ok", "message": "Message Sent", "origination_message_id": "abc"}}


@pytest.fixture
def srv():
    s = Server(); yield s; s.close()


def make(srv, **kw):
    return c.Client(KEY, host=srv.url, **kw)


def send(cl):
    return cl.sms.send(to="12025550123", message="Hi", bind_name="b", sender="12345")


def test_send(srv):
    srv.answers = [SENT]
    assert send(make(srv)).origination_message_id.actual_instance == "abc"
    method, path, headers, body = srv.calls[0]
    assert (method, path) == ("POST", "/api/v1/sms/send/")
    assert headers["Authorization"] == KEY and headers["Content-Type"] == "application/json"
    assert json.loads(body) == {"from": "12345", "to": "12025550123", "message": "Hi", "bind_name": "b"}


def test_long_message_returns_list(srv):
    srv.answers = [{"json": {"status": "ok", "origination_message_id": ["a", "b"]}}]
    assert send(make(srv)).origination_message_id.actual_instance == ["a", "b"]


def test_429_is_retried_with_the_given_wait(srv, monkeypatch):
    waits = []; monkeypatch.setattr(c.time, "sleep", waits.append)
    srv.answers = [{"status": 429, "headers": {"X-RateLimit-Reset": "7"}}, SENT]
    send(make(srv)); assert waits == [7] and len(srv.calls) == 2


@pytest.mark.parametrize("reset,calls", [("1", 3), ("3600", 1)])
def test_429_gives_up(srv, monkeypatch, reset, calls):
    monkeypatch.setattr(c.time, "sleep", lambda s: None)
    err = {"error": {"code": 429, "message": "Too many request", "reason": "API Rate limit exceeded"}}
    srv.answers = [{"status": 429, "json": err, "headers": {"X-RateLimit-Reset": reset}}]
    with pytest.raises(ApiException) as e: send(make(srv, max_retries=2))
    assert e.value.status == 429 and len(srv.calls) == calls


@pytest.mark.parametrize("answer", [{**SENT, "delay": 1}, {"drop": True}])
def test_send_is_never_repeated_when_the_result_is_unknown(srv, answer):
    srv.answers = [answer]
    with pytest.raises(c.ResultUnknown): send(make(srv, timeout=0.3))
    time.sleep(0.2); assert len(srv.calls) == 1


@pytest.mark.parametrize("status", [500, 502, 503])
def test_send_is_never_repeated_after_5xx(srv, status):
    srv.answers = [{"status": status, "raw": b"<html>", "type": "text/html", "headers": {"Retry-After": "0"}}]
    with pytest.raises(Exception): send(make(srv))
    assert len(srv.calls) == 1


def test_no_connection():
    with socket.socket() as s: s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]
    with pytest.raises(c.ConnectionFailed): c.Client(KEY, host="http://127.0.0.1:%d" % port).balance()


def test_error_body_is_parsed(srv):
    srv.answers = [{"status": 401, "signature": "", "json": {"error": {"code": 401, "message": "Unauthorized", "reason": "Invalid token"}}}]
    with pytest.raises(UnauthorizedException) as e: make(srv).balance()
    assert e.value.data.error.code == 401 and e.value.data.error.reason == "Invalid token" and KEY not in str(e.value)


def test_wrong_signature(srv):
    srv.answers = [{"json": {"balance": 1.0, "od": 0.0, "currency": "USD"}, "signature": "0" * 64}]
    with pytest.raises(c.InvalidSignature): make(srv).balance()


def test_unknown_id_is_not_found(srv):
    cl = make(srv)
    for data, calls in (({}, [cl.numbers.inbound_order, cl.numbers.inbound_number, cl.numbers.inbound_package,
                              cl.numbers.inbound_country, cl.numbers.inbound_destination, cl.account.client_kyc]),
                        ([], [cl.whatsapp.whatsapp_business, cl.whatsapp.whatsapp_number,
                              cl.whatsapp.whatsapp_template, cl.whatsapp.whatsapp_interactive])):
        srv.answers = [{"json": {"data": data}}]
        for call in calls:
            with pytest.raises(NotFoundException): call("missing")


def test_empty_lists_are_not_errors(srv):
    srv.answers = [{"json": {"data": [], "total_count": 0}}]; cl = make(srv)
    for call in (cl.numbers.inbound_orders, cl.account.kyc_types, cl.account.client_kycs, cl.whatsapp.whatsapp_numbers):
        assert call().data == []


def test_recording_is_bytes(srv):
    srv.answers = [{"raw": b"ID3\x00\xff", "type": "audio/mpeg", "signature": ""}]
    assert bytes(make(srv).voice.get_call_recording("call-123")) == b"ID3\x00\xff"


def test_bad_settings():
    with pytest.raises(ValueError): c.Client(" ")
    with pytest.raises(ValueError): c.Client(KEY, host="http://api.par-infinity.com/api/v1")


def test_webhook():
    body, now = b'{"event_id":"1"}', str(int(time.time()))
    def sign(ts, b=body): return "sha256=" + hmac.new(b"s", ts.encode() + b"." + b, hashlib.sha256).hexdigest()
    ok = {"x-webhook-timestamp": now, "X-Webhook-Signature": sign(now)}
    old = str(int(now) - 400)
    assert webhooks.verify("s", ok, body)
    assert not webhooks.verify("s", ok, body + b" ")
    assert not webhooks.verify("other", ok, body)
    assert not webhooks.verify("s", {}, body)
    assert not webhooks.verify("s", {"X-Webhook-Timestamp": old, "X-Webhook-Signature": sign(old)}, body)


def test_trunk_update_sends_only_what_was_set(srv):
    from parinfinity.models.update_inbound_trunk_request import UpdateInboundTrunkRequest as Update
    srv.answers = [{"json": {"status": "ok"}}]
    make(srv).numbers.inbound_trunk_update("t1", Update(label="New"))
    assert json.loads(srv.calls[0][3]) == {"label": "New"}


def test_trunk_takes_plain_addresses(srv):
    from parinfinity.models.create_inbound_trunk_request import CreateInboundTrunkRequest as Create
    srv.answers = [{"status": 201, "json": {"status": "ok"}}]
    make(srv).numbers.inbound_trunk_create(Create(label="Main", destinations=["203.0.113.10:5060", "198.51.100.7"]))
    assert json.loads(srv.calls[0][3])["destinations"] == ["203.0.113.10:5060", "198.51.100.7"]


def test_trunk_update_never_sends_null(srv):
    # the API resets transport, strip, prefix and suffix when they are sent as null
    from parinfinity.models.update_inbound_trunk_request import UpdateInboundTrunkRequest as Update
    srv.answers = [{"json": {"status": "ok"}}]
    make(srv).numbers.inbound_trunk_update("t1", Update(label="New", transport=None, strip=None, prefix=None, suffix=None))
    assert json.loads(srv.calls[0][3]) == {"label": "New"}


CHAT = {"id": "1", "object": "chat.completion", "created": 1, "model": "m", "choices": [{"index": 0, "message": {"role": "assistant", "content": "Hi"}}]}


def test_chat_text_and_image(srv):
    srv.answers = [{"json": CHAT}]
    parts = [ChatContentPart(type="text", text="What is this?"),
             ChatContentPart(type="image_url", image_url=ChatContentPartImageUrl(url="https://example.com/a.png"))]
    raw = [{"type": "text", "text": "What is this?"}, {"type": "image_url", "image_url": {"url": "https://example.com/a.png"}}]
    ai = c.Client(KEY, host=srv.url).ai
    for content in ("Hello", parts, raw):
        answer = ai.create_open_ai_chat_completion(OpenAIChatRequest(model="m", messages=[ChatMessage(role="user", content=content)]))
        assert answer.choices[0].message.content == "Hi"
    sent = [json.loads(c[3])["messages"][0]["content"] for c in srv.calls]
    assert sent == ["Hello", raw, raw]


@pytest.mark.parametrize("answer", [{"raw": b'data: {"id": "1"}\n\ndata: [DONE]\n\n', "type": "text/event-stream", "signature": ""},
                                    {"raw": b"Hello\n", "type": "text/plain; charset=utf-8", "signature": ""}])
def test_stream_and_plain_text_are_not_supported(srv, answer):
    """The README says so. When this fails, they work: change the README."""
    srv.answers = [answer]
    ai, messages = c.Client(KEY, host=srv.url).ai, [ChatMessage(role="user", content="Hello")]
    for call in (lambda: ai.create_open_ai_chat_completion(OpenAIChatRequest(model="m", stream=True, messages=messages)),
                 lambda: ai.create_chat_completion(ChatCompletionRequest(model="m", stream=True, messages=messages)),
                 lambda: ai.create_open_ai_transcription(("a.mp3", b"x"), "m", response_format="text")):
        with pytest.raises(Exception): print("NOFAIL", repr(call()))
