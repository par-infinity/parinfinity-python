# parinfinity.RCSApi

All URIs are relative to *https://api.par-infinity.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**list_rcs_agents**](RCSApi.md#list_rcs_agents) | **GET** /rcs/agents/ | List your RCS agents
[**list_rcs_templates**](RCSApi.md#list_rcs_templates) | **GET** /rcs/templates/ | List your RCS templates
[**rcs_capabilities**](RCSApi.md#rcs_capabilities) | **GET** /rcs/capabilities/ | Check if a number can receive RCS
[**rcs_message_status**](RCSApi.md#rcs_message_status) | **GET** /rcs/status/ | Get the status of an RCS message
[**revoke_rcs_message**](RCSApi.md#revoke_rcs_message) | **POST** /rcs/revoke/ | Take back an RCS message
[**send_rcs_message**](RCSApi.md#send_rcs_message) | **POST** /rcs/send/ | Send an RCS message


# **list_rcs_agents**
> ListRcsAgentsResponse list_rcs_agents()

List your RCS agents

The API key needs the **rcs** scope and RCS must be active on your account.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.list_rcs_agents_response import ListRcsAgentsResponse
from parinfinity.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.par-infinity.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = parinfinity.Configuration(
    host = "https://api.par-infinity.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with parinfinity.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = parinfinity.RCSApi(api_client)

    try:
        # List your RCS agents
        api_response = api_instance.list_rcs_agents()
        print("The response of RCSApi->list_rcs_agents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RCSApi->list_rcs_agents: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ListRcsAgentsResponse**](ListRcsAgentsResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**405** | Method Not Allowed |  -  |
**429** | Too Many Requests |  -  |
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_rcs_templates**
> ListRcsTemplatesResponse list_rcs_templates()

List your RCS templates

The API key needs the **rcs** scope and RCS must be active on your account.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.list_rcs_templates_response import ListRcsTemplatesResponse
from parinfinity.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.par-infinity.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = parinfinity.Configuration(
    host = "https://api.par-infinity.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with parinfinity.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = parinfinity.RCSApi(api_client)

    try:
        # List your RCS templates
        api_response = api_instance.list_rcs_templates()
        print("The response of RCSApi->list_rcs_templates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RCSApi->list_rcs_templates: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ListRcsTemplatesResponse**](ListRcsTemplatesResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**405** | Method Not Allowed |  -  |
**429** | Too Many Requests |  -  |
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rcs_capabilities**
> RcsCapabilitiesResponse rcs_capabilities(var_from, to)

Check if a number can receive RCS

The API key needs the **rcs** scope and RCS must be active on your account.

`reachable` is `false` when the phone has no RCS, or when your agent is not launched on its network. `features` lists what the
phone supports.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.rcs_capabilities_response import RcsCapabilitiesResponse
from parinfinity.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.par-infinity.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = parinfinity.Configuration(
    host = "https://api.par-infinity.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with parinfinity.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = parinfinity.RCSApi(api_client)
    var_from = 'my-agent' # str | Agent ID
    to = '12025550123' # str | Number in international format

    try:
        # Check if a number can receive RCS
        api_response = api_instance.rcs_capabilities(var_from, to)
        print("The response of RCSApi->rcs_capabilities:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RCSApi->rcs_capabilities: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **var_from** | **str**| Agent ID | 
 **to** | **str**| Number in international format | 

### Return type

[**RcsCapabilitiesResponse**](RcsCapabilitiesResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**405** | Method Not Allowed |  -  |
**422** | Unprocessable Entity |  -  |
**429** | Too Many Requests |  -  |
**500** | Internal Server Error |  -  |
**502** | Bad Gateway |  -  |
**503** | Service Unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **rcs_message_status**
> RcsMessageStatusResponse rcs_message_status(message_id)

Get the status of an RCS message

The API key needs the **rcs** scope and RCS must be active on your account.

`status` is `queued`, `sent`, `delivered`, `read`, `failed`, `revoked`, or `expired` (its `ttl` ended before it was delivered).


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.rcs_message_status_response import RcsMessageStatusResponse
from parinfinity.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.par-infinity.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = parinfinity.Configuration(
    host = "https://api.par-infinity.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with parinfinity.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = parinfinity.RCSApi(api_client)
    message_id = '0b7f2c3e-6a41-4c2d-9d55-2f1e8a7b9c10' # str | `id` from **Send an RCS message**

    try:
        # Get the status of an RCS message
        api_response = api_instance.rcs_message_status(message_id)
        print("The response of RCSApi->rcs_message_status:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RCSApi->rcs_message_status: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **message_id** | **str**| &#x60;id&#x60; from **Send an RCS message** | 

### Return type

[**RcsMessageStatusResponse**](RcsMessageStatusResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**405** | Method Not Allowed |  -  |
**422** | Unprocessable Entity |  -  |
**429** | Too Many Requests |  -  |
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **revoke_rcs_message**
> RevokeRcsMessageResponse revoke_rcs_message(revoke_rcs_message_request)

Take back an RCS message

The API key needs the **rcs** scope and RCS must be active on your account.

Works while the message is `sent` and not delivered yet. `revoked` is `false` when it was too late.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.revoke_rcs_message_request import RevokeRcsMessageRequest
from parinfinity.models.revoke_rcs_message_response import RevokeRcsMessageResponse
from parinfinity.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.par-infinity.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = parinfinity.Configuration(
    host = "https://api.par-infinity.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with parinfinity.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = parinfinity.RCSApi(api_client)
    revoke_rcs_message_request = {"message_id":"0b7f2c3e-6a41-4c2d-9d55-2f1e8a7b9c10"} # RevokeRcsMessageRequest | 

    try:
        # Take back an RCS message
        api_response = api_instance.revoke_rcs_message(revoke_rcs_message_request)
        print("The response of RCSApi->revoke_rcs_message:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RCSApi->revoke_rcs_message: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **revoke_rcs_message_request** | [**RevokeRcsMessageRequest**](RevokeRcsMessageRequest.md)|  | 

### Return type

[**RevokeRcsMessageResponse**](RevokeRcsMessageResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**405** | Method Not Allowed |  -  |
**415** | Unsupported Media Type |  -  |
**422** | Unprocessable Entity |  -  |
**429** | Too Many Requests |  -  |
**500** | Internal Server Error |  -  |
**502** | Bad Gateway |  -  |
**503** | Service Unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **send_rcs_message**
> SendRcsMessageResponse send_rcs_message(send_rcs_message_request)

Send an RCS message

The API key needs the **rcs** scope and RCS must be active on your account. Your main KYC must be completed.

What to send depends on `message_type`:

- `text`: `message` (up to 3072 characters).
- `file`: `media_id` (from **Media**) or `link`, and optionally `thumbnail`. Links must be public and must not redirect.
- `card`: `card`, one rich card.
- `carousel`: `cards`, 2 to 10 rich cards, and optionally `card_width`.
- `template`: `template_id` and its `variables`. Templates are made on **RCS → Templates**.

`suggestions` adds up to 11 buttons below the message (reply, open a link, call, show or share a location, calendar event, copy
text). A card has up to 4 of its own.

The answer is `200` also when Google refused the message: check `status` (`sent` or `failed`). `error_code` `404` means that
the number cannot be reached by RCS with this agent: send it another way, for example by SMS. `503` in `error_code` means Google
was busy and did not take the message.

A message is charged when it is delivered: the text rate of your RCS rate plan for `text`, the rich rate for everything else.
If RCS is blocked in your rate plan, the answer is `403`.

A number on your opt-out list for RCS answers `403`. After a user taps **Unsubscribe** in Google Messages, only messages with
`traffic_type` `authentication`, `service_request` or `acknowledgement` can be sent to them.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.send_rcs_message_request import SendRcsMessageRequest
from parinfinity.models.send_rcs_message_response import SendRcsMessageResponse
from parinfinity.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.par-infinity.com/api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = parinfinity.Configuration(
    host = "https://api.par-infinity.com/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with parinfinity.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = parinfinity.RCSApi(api_client)
    send_rcs_message_request = {"from":"my-agent","to":"12025550123","message_type":"text","traffic_type":"transaction","message":"Your order has been shipped"} # SendRcsMessageRequest | 

    try:
        # Send an RCS message
        api_response = api_instance.send_rcs_message(send_rcs_message_request)
        print("The response of RCSApi->send_rcs_message:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RCSApi->send_rcs_message: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **send_rcs_message_request** | [**SendRcsMessageRequest**](SendRcsMessageRequest.md)|  | 

### Return type

[**SendRcsMessageResponse**](SendRcsMessageResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**405** | Method Not Allowed |  -  |
**415** | Unsupported Media Type |  -  |
**422** | Unprocessable Entity |  -  |
**429** | Too Many Requests |  -  |
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

