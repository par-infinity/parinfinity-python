# parinfinity.AIApi

All URIs are relative to *https://api.par-infinity.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_chat_completion**](AIApi.md#create_chat_completion) | **POST** /ai/chat/completions/ | Chat completion
[**create_transcription**](AIApi.md#create_transcription) | **POST** /ai/audio/transcriptions/ | Transcribe audio
[**get_ai_request**](AIApi.md#get_ai_request) | **GET** /ai/requests/{request_id}/ | Get an AI request


# **create_chat_completion**
> AIRequest create_chat_completion(idempotency_key, chat_completion_request)

Chat completion

Send a conversation to a model and get its answer. The answer is in `result`.

Tools are never run by us: when the model wants one, `result` has the tool call for you to run. Streaming is not
available: leave `stream` out.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.ai_request import AIRequest
from parinfinity.models.chat_completion_request import ChatCompletionRequest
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
    api_instance = parinfinity.AIApi(api_client)
    idempotency_key = 'order-1042-summary' # str | 8 to 128 characters, different for each new request.
    chat_completion_request = parinfinity.ChatCompletionRequest() # ChatCompletionRequest | 

    try:
        # Chat completion
        api_response = api_instance.create_chat_completion(idempotency_key, chat_completion_request)
        print("The response of AIApi->create_chat_completion:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AIApi->create_chat_completion: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **idempotency_key** | **str**| 8 to 128 characters, different for each new request. | 
 **chat_completion_request** | [**ChatCompletionRequest**](ChatCompletionRequest.md)|  | 

### Return type

[**AIRequest**](AIRequest.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Completed |  -  |
**202** | Not finished yet, or the charge is still being settled; ask again with **Get an AI request** |  -  |
**400** | The request is not valid |  -  |
**401** | Missing or invalid API key |  -  |
**402** | Balance not available |  -  |
**403** | AI or the model is not enabled for your account, or the API key has no ai scope |  -  |
**405** | Method Not Allowed |  -  |
**409** | The Idempotency-Key was used for a different request, or the account changed meanwhile; try again |  -  |
**413** | The request is too large |  -  |
**415** | Unsupported Media Type |  -  |
**429** | A limit of your account or API key was reached |  -  |
**501** | Streaming is not available |  -  |
**502** | The request failed |  -  |
**503** | The service is not available; try again later |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_transcription**
> AIRequest create_transcription(idempotency_key, file, model, extra_args=extra_args, var_async=var_async)

Transcribe audio

Turn an audio file into text. By default the file is queued and the answer is `202`: ask for the result with
**Get an AI request**. With `async` = `false` the answer has the result.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.ai_request import AIRequest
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
    api_instance = parinfinity.AIApi(api_client)
    idempotency_key = 'order-1042-summary' # str | 8 to 128 characters, different for each new request.
    file = None # bytes | The audio file. Size and length are limited by your account.
    model = 'model_example' # str | A model enabled for your account.
    extra_args = 'extra_args_example' # str | Optional JSON text with `language`, `prompt` or `temperature`. (optional)
    var_async = 'true' # str | `false`: wait for the result. (optional) (default to 'true')

    try:
        # Transcribe audio
        api_response = api_instance.create_transcription(idempotency_key, file, model, extra_args=extra_args, var_async=var_async)
        print("The response of AIApi->create_transcription:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AIApi->create_transcription: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **idempotency_key** | **str**| 8 to 128 characters, different for each new request. | 
 **file** | **bytes**| The audio file. Size and length are limited by your account. | 
 **model** | **str**| A model enabled for your account. | 
 **extra_args** | **str**| Optional JSON text with &#x60;language&#x60;, &#x60;prompt&#x60; or &#x60;temperature&#x60;. | [optional] 
 **var_async** | **str**| &#x60;false&#x60;: wait for the result. | [optional] [default to &#39;true&#39;]

### Return type

[**AIRequest**](AIRequest.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Completed |  -  |
**202** | Not finished yet, or the charge is still being settled; ask again with **Get an AI request** |  -  |
**400** | The request is not valid |  -  |
**401** | Missing or invalid API key |  -  |
**402** | Balance not available |  -  |
**403** | AI or the model is not enabled for your account, or the API key has no ai scope |  -  |
**405** | Method Not Allowed |  -  |
**409** | The Idempotency-Key was used for a different request, or the account changed meanwhile; try again |  -  |
**413** | The file is too large or too long |  -  |
**415** | The audio format is not supported |  -  |
**429** | A limit of your account or API key was reached |  -  |
**502** | The request failed |  -  |
**503** | The service is not available; try again later |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_ai_request**
> AIRequest get_ai_request(request_id)

Get an AI request

The state, result, usage and charge of one of your AI requests.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.ai_request import AIRequest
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
    api_instance = parinfinity.AIApi(api_client)
    request_id = 'request_id_example' # str | `request_id` from the answer of the request

    try:
        # Get an AI request
        api_response = api_instance.get_ai_request(request_id)
        print("The response of AIApi->get_ai_request:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AIApi->get_ai_request: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_id** | **str**| &#x60;request_id&#x60; from the answer of the request | 

### Return type

[**AIRequest**](AIRequest.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Completed |  -  |
**202** | Not finished yet, or the charge is still being settled; ask again with **Get an AI request** |  -  |
**401** | Missing or invalid API key |  -  |
**403** | The API key has no ai scope |  -  |
**404** | Request not found |  -  |
**405** | Method Not Allowed |  -  |
**429** | API rate limit exceeded |  -  |
**502** | The request failed |  -  |
**503** | The service is not available; try again later |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

