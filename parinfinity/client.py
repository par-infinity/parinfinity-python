"""Handwritten client on top of the generated code. Regenerating the SDK does not change this file.

    from parinfinity.client import Client

    client = Client("YOUR_API_KEY")
    sent = client.sms.send(to="12025550123", message="Hello", bind_name="my-sms-account")
    print(sent.origination_message_id)
"""
import hashlib
import hmac
import json
import re
import time
from typing import List, Optional, Union
from urllib.parse import urlsplit

import urllib3

from parinfinity.api.account_api import AccountApi
from parinfinity.api.ai_api import AIApi
from parinfinity.api.email_api import EmailApi
from parinfinity.api.flow_api import FlowApi
from parinfinity.api.media_api import MediaApi
from parinfinity.api.numbers_api import NumbersApi
from parinfinity.api.rcs_api import RCSApi
from parinfinity.api.sms_api import SMSApi
from parinfinity.api.voice_api import VoiceApi
from parinfinity.api.whats_app_api import WhatsAppApi
from parinfinity.api_client import ApiClient
from parinfinity.configuration import Configuration
from parinfinity.exceptions import NotFoundException, OpenApiException
from parinfinity.models.sms_send import SmsSend
from parinfinity.models.sms_send_batch import SmsSendBatch

DEFAULT_HOST = "https://api.par-infinity.com/api/v1"
LOCAL_HOSTS = ("localhost", "127.0.0.1", "::1")

# GET paths for one item. The API answers an unknown ID with 200 and empty `data`.
SINGLE_ITEM = re.compile(
    r"/(?:kyc/(?!types/|documents/)[^/]+"
    r"|inbound/(?:countries|destinations|packages|orders|numbers|trunks)/[^/]+"
    r"|whatsapp/(?:business|number|template|interactive)/[^/]+)/$"
)


class ConnectionFailed(OpenApiException):
    """The API could not be reached. The request was not sent, so it is safe to try again."""


class ResultUnknown(OpenApiException):
    """The connection broke or timed out after the request was sent.

    The API may have processed it. Before repeating a send, a call or an order, check whether it went through:
    repeating it blindly can charge you twice.
    """


class InvalidSignature(OpenApiException):
    """X-Signature-SHA256 does not match the response."""


class _Transport(ApiClient):
    """Adds a default timeout, 429 retries, signature checks and "not found" errors to every generated method."""

    def __init__(self, configuration, api_key, timeout, max_retries, max_wait):
        super().__init__(configuration)
        self._api_key = api_key
        self._timeout = timeout
        self._max_retries = max_retries
        self._max_wait = max_wait
        self.user_agent = "parinfinity-python/0.2.1"

    def call_api(self, method, url, header_params=None, body=None, post_params=None, _request_timeout=None):
        attempt = 0
        while True:
            try:
                response = super().call_api(method, url, header_params, body, post_params,
                                            _request_timeout or self._timeout)
                content = response.read()
            except urllib3.exceptions.MaxRetryError as e:
                raise ConnectionFailed("Could not connect to the API: %s" % e.reason) from e
            except urllib3.exceptions.HTTPError as e:
                raise ResultUnknown("No complete answer from the API (%s). The request may have been processed."
                                    % type(e).__name__) from e
            # The API sends 429 before it processes anything, so a retry never repeats a send.
            if response.status == 429 and attempt < self._max_retries:
                wait = self._wait(response, attempt)
                if wait <= self._max_wait:
                    attempt += 1
                    time.sleep(wait)
                    continue
            self._check_signature(response, content)
            self._check_found(method, url, response, content)
            return response

    @staticmethod
    def _wait(response, attempt):
        """Seconds until the limit resets, as the API says; else 1, 2, 4..."""
        reset = response.headers.get("X-RateLimit-Reset") or ""
        return int(reset) if reset.isdigit() and int(reset) > 0 else 2 ** attempt

    def _check_signature(self, response, content):
        # Not every answer is signed: refused keys and streamed recordings are not.
        sent = response.headers.get("X-Signature-SHA256")
        if sent:
            expected = hmac.new(self._api_key.encode(), content, hashlib.sha256).hexdigest()
            if not hmac.compare_digest(expected.encode(), sent.strip().lower().encode()):
                raise InvalidSignature("The response signature is wrong: the response was changed on the way.")

    @staticmethod
    def _check_found(method, url, response, content):
        if method != "GET" or response.status != 200 or not SINGLE_ITEM.search(urlsplit(url).path):
            return
        try:
            data = json.loads(content)
        except ValueError:
            return
        if isinstance(data, dict) and "data" in data and not data["data"]:
            raise NotFoundException(status=404, reason="Not found: no item has this ID", body=content.decode())


class Sms:
    """`client.sms`. The generated methods are at `client.sms.api`."""

    def __init__(self, api_client):
        self.api = SMSApi(api_client)

    def send(self, to: str, message: str, bind_name: str, sender: Optional[str] = None,
             pe_id: Optional[str] = None, template_id: Optional[str] = None):
        """Send one SMS. `bind_name` is your SMS account; without `sender` the saved sender ID is used."""
        return self.api.send_sms(SmsSend(**_given(
            to=to, message=message, bind_name=bind_name, var_from=sender, pe_id=pe_id, template_id=template_id)))

    def send_batch(self, to: List[str], message: str, bind_name: str, campaign_name: str,
                   sender: Optional[str] = None, sender_by_country: Optional[bool] = None,
                   pe_id: Optional[str] = None, template_id: Optional[str] = None):
        """Send the same SMS to many numbers."""
        return self.api.send_sms_batch(SmsSendBatch(**_given(
            phone_numbers=to, message=message, bind_name=bind_name, campaign_name=campaign_name, var_from=sender,
            sender_by_country=sender_by_country, pe_id=pe_id, template_id=template_id)))

    def status(self, message_id: Union[str, List[str]], date: str):
        """Status of up to 10 messages. `date` is the UTC day they were sent, DD-MM-YYYY."""
        ids = message_id if isinstance(message_id, str) else ",".join(message_id)
        return self.api.sms_status(ids, date)


class Client:
    """All API areas with one API key (portal: System > API Keys).

    timeout: seconds per request. max_retries: retries after 429 only; a wait longer than max_wait seconds is not
    waited for, the 429 is raised instead.
    """

    def __init__(self, api_key: str, host: str = DEFAULT_HOST, timeout: float = 30.0,
                 max_retries: int = 3, max_wait: float = 60.0):
        api_key = (api_key or "").strip()
        if not api_key:
            raise ValueError("api_key is required")
        parts = urlsplit(host)
        if parts.scheme != "https" and parts.hostname not in LOCAL_HOSTS:
            raise ValueError("host must start with https://, or the API key would be sent unencrypted")
        configuration = Configuration(
            host=host.rstrip("/"), api_key={"ApiKeyAuth": api_key},
            # Only a connection that was never made is retried here, never a request that was sent.
            retries=urllib3.Retry(total=None, connect=2, read=False, status=0, other=0, redirect=False,
                                  backoff_factor=0.5, respect_retry_after_header=False))
        self.api_client = _Transport(configuration, api_key, float(timeout), max_retries, max_wait)
        self.sms = Sms(self.api_client)
        self.account = AccountApi(self.api_client)
        self.numbers = NumbersApi(self.api_client)
        self.voice = VoiceApi(self.api_client)
        self.email = EmailApi(self.api_client)
        self.whatsapp = WhatsAppApi(self.api_client)
        self.rcs = RCSApi(self.api_client)
        self.media = MediaApi(self.api_client)
        self.flow = FlowApi(self.api_client)
        self.ai = AIApi(self.api_client)

    def balance(self):
        """Balance, overdraft and currency of the account."""
        return self.account.client_balance()


def _given(**values):
    return {k: v for k, v in values.items() if v is not None}
