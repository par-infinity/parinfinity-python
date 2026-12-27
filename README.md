# PAR Infinity Python SDK

Send SMS, email, WhatsApp and RCS messages, make calls and manage numbers. Needs Python 3.11 or newer.

[SDK page](https://par-infinity.com/developers/sdks/) | [API reference](https://par-infinity.com/developers/api/)

## Install

```bash
pip install parinfinity
```

## Use

```python
import os
from parinfinity.client import Client

client = Client(os.environ["PARINFINITY_API_KEY"])   # portal: System > API Keys

print(client.balance().balance)

sent = client.sms.send(to="12025550123", message="Hello", bind_name="my-sms-account")
message_id = sent.origination_message_id.actual_instance   # a list for messages over 159 characters
print(client.sms.status(message_id, date="25-12-2026"))    # the UTC day it was sent
```

`bind_name` is the name of your SMS account in the portal.

## All areas

`client.sms`, `client.account`, `client.numbers`, `client.voice`, `client.email`, `client.whatsapp`, `client.rcs`,
`client.media`, `client.flow` and `client.ai`. Every method is described in [docs](docs). For example:

```python
for order in client.numbers.inbound_orders(page_number=1, page_size=50).data:
    print(order)
```

## Errors

| Exception | Meaning |
|---|---|
| `parinfinity.exceptions.ApiException` | The API refused the request. See `status` and `data.error.reason` (AI: `data.error.message`) |
| `parinfinity.exceptions.NotFoundException` | No item has this ID |
| `parinfinity.client.ConnectionFailed` | Not sent; safe to try again |
| `parinfinity.client.ResultUnknown` | Sent, but no answer. **Check before repeating a send, call or order: it may have been processed** |
| `parinfinity.client.InvalidSignature` | The response was changed on the way |

When the rate limit is reached (429) the SDK waits and tries again, up to 3 times. It repeats nothing else that was sent.

## Webhooks

```python
from parinfinity import webhooks

if not webhooks.verify(secret, request.headers, request.body):   # the raw body, before parsing JSON
    return 401
```

Events can arrive more than once: ignore an `event_id` you already processed.

## AI

- Do not set `stream`, and do not use the plain text format for transcriptions: the SDK reads JSON answers only. The call raises an error after the API did the work, so it can be charged. To stream, use a library made for OpenAI with the base URL `https://api.par-infinity.com/api/v1/ai/openai`.
- An answer can take longer than the usual 30 seconds: set `timeout` when you make the client.

## Changed in 0.2.0

- New: RCS messages, and the AI endpoints in the OpenAI format.
- `create_transcription` and `create_chat_completion` take `idempotency_key` after the other required values, because it is optional now. **Change your calls, or pass the values by name.**

## License

MIT, see [LICENSE](LICENSE).
