"""Calls every endpoint of the spec against the local server, with bodies made from the spec's own examples."""
import json, re
from pathlib import Path
import pytest
from pydantic import BaseModel
import inspect, typing
from parinfinity.client import Client
from server import KEY, Server

SPEC = json.loads((Path(__file__).resolve().parents[2] / "openapi.json").read_text())
OPS = [(m, p, o) for p, ops in SPEC["paths"].items() for m, o in ops.items()]


FORMATS = {"date-time": "2026-01-02T03:04:05+00:00", "uuid": "2d79c31a-a55c-5bb7-9ea3-eb0e2e26d3ba", "email": "a@example.com"}


def arg(names, name):
    name = name.lower().replace("-", "_")
    return next(n for n in names if n in (name, "var_" + name))


def ref(x):
    while "$ref" in x:
        n = SPEC
        for k in x["$ref"][2:].split("/"): n = n[k]
        x = n
    return x


def sample(s, depth=0):
    s = ref(s)
    if "example" in s: return s["example"]
    if s.get("enum"): return s["enum"][0]
    if "allOf" in s:
        out = {}
        for part in s["allOf"]: out.update(sample(part, depth + 1))
        return out
    for k in ("oneOf", "anyOf"):
        if k in s: return sample(s[k][0], depth + 1)
    if s.get("format") in FORMATS: return FORMATS[s["format"]]
    t = s.get("type")
    if t == "object" or "properties" in s:
        return {k: sample(v, depth + 1) for k, v in s.get("properties", {}).items()} if depth < 9 else {}
    if t == "array": return [sample(s["items"], depth + 1)] * max(1, s.get("minItems", 1))
    return {"integer": max(1, s.get("minimum", 1)), "number": 1.5, "boolean": True}.get(t, "x" * max(6, s.get("minLength", 0)))


def norm(s): return re.sub("[^a-z0-9]", "", s.lower())


def find(client, op):
    for area in (client.sms.api, client.account, client.numbers, client.voice, client.email, client.whatsapp,
                 client.rcs, client.media, client.flow, client.ai):
        for name in dir(area):
            if norm(name) == norm(op["operationId"]): return getattr(area, name)
    raise AssertionError("no SDK method for " + op["operationId"])


@pytest.mark.parametrize("method,path,op", OPS, ids=[o["operationId"] for _, _, o in OPS])
def test_endpoint(method, path, op):
    srv = Server()
    try:
        client = Client(KEY, host=srv.url); fn = find(client, op)
        code, resp = next((k, ref(v)) for k, v in op["responses"].items() if k[0] == "2")
        ctype, media = next(iter(resp["content"].items()))
        answer = {"status": int(code), "type": ctype}
        if ctype == "application/json":
            examples = media.get("examples")
            sent = media.get("example") or (ref(next(iter(examples.values())))["value"] if examples else sample(media["schema"]))
            answer["json"] = sent
        else: answer["raw"] = b"audio"
        srv.answers = [answer]
        kwargs = {}
        for q in map(ref, op.get("parameters", [])):
            if q.get("required"): kwargs[q["name"]] = q.get("example", sample(q["schema"]))
        names = [n for n in inspect.signature(fn).parameters if not n.startswith("_")]
        kwargs = {arg(names, k): v for k, v in kwargs.items()}
        if "requestBody" in op:
            rb = ref(op["requestBody"]); ct, m = next(iter(rb["content"].items())); schema = ref(m["schema"])
            if ct == "multipart/form-data":
                for k, v in schema["properties"].items():
                    if k in schema.get("required", []):
                        kwargs[arg(names, k)] = ("a.pdf", b"file") if v.get("format") == "binary" else sample(v)
            else:
                body = next(n for n in names if n not in kwargs and inspect.signature(fn).parameters[n].default is inspect.Parameter.empty)
                hint = typing.get_type_hints(inspect.unwrap(fn))[body]
                cls = next((t for t in (hint, *typing.get_args(hint)) if isinstance(t, type) and issubclass(t, BaseModel)), None)
                ex = m.get("example") or (ref(next(iter(m["examples"].values())))["value"] if m.get("examples") else sample(schema))
                kwargs[body] = cls.from_dict(ex) if cls else ex
        result = fn(**kwargs)
        assert result is not None
        sm, spath, headers, _ = srv.calls[0]
        assert sm == method.upper() and headers["Authorization"] == KEY
        assert re.fullmatch("/api/v1" + re.sub(r"\\{\w+\\}", "[^/]+", re.escape(path)), spath.split("?")[0])
        if ctype == "application/json":
            assert set(result.to_dict()) >= {k for k, v in sent.items() if v is not None}
    finally: srv.close()
