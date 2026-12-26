# parinfinity.VoiceApi

All URIs are relative to *https://api.par-infinity.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**call_recordings**](VoiceApi.md#call_recordings) | **GET** /call/recordings/ | List Call Recordings
[**get_call_recording**](VoiceApi.md#get_call_recording) | **GET** /call/recording/{call_id}/ | Download a call recording
[**make_voice_call**](VoiceApi.md#make_voice_call) | **POST** /voice/call/ | Make a Voice call


# **call_recordings**
> ListCallRecordingsResponse call_recordings(var_date=var_date, page_number=page_number, page_size=page_size)

List Call Recordings

Your recorded calls of one UTC day, newest first (answered calls whose recording belongs to your account).
Download one with `recording_path` (`GET /call/recording/{call_id}/?date=...`). A call that ended in the last
few minutes may be listed before its file is ready (the download then answers "Recording not ready yet").


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.list_call_recordings_response import ListCallRecordingsResponse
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
    api_instance = parinfinity.VoiceApi(api_client)
    var_date = '06-12-2026' # str | UTC day, DD-MM-YYYY (default today). (optional)
    page_number = 1 # int |  (optional) (default to 1)
    page_size = 10 # int |  (optional) (default to 10)

    try:
        # List Call Recordings
        api_response = api_instance.call_recordings(var_date=var_date, page_number=page_number, page_size=page_size)
        print("The response of VoiceApi->call_recordings:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VoiceApi->call_recordings: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **var_date** | **str**| UTC day, DD-MM-YYYY (default today). | [optional] 
 **page_number** | **int**|  | [optional] [default to 1]
 **page_size** | **int**|  | [optional] [default to 10]

### Return type

[**ListCallRecordingsResponse**](ListCallRecordingsResponse.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_call_recording**
> bytes get_call_recording(call_id, var_date=var_date)

Download a call recording

Download the recording of one answered call on your PBX as an audio file, sent as an attachment.
Recordings are MP3 (`audio/mpeg`) today, but the format may change: use the `Content-Type` header (and the
file name's extension in `Content-Disposition`) to know the format. A successful answer always has an audio
type (or `application/octet-stream`); errors are `application/json`.

`call_id` can be any of:
- `call_id` from the `call_notification` webhook
- `originate_call_id` returned by `POST /voice/call`
- `call_id` from `GET /reports/voice`

The recording is uploaded a few seconds after the call ends. Until then (for up to 10 minutes after the call)
the answer is `404` with the message `Recording not ready yet` and a `Retry-After` header (seconds): wait and
try again. Only answered, recorded calls of your own account are found; every other case (no recording, not
your call, removed after your recording retention period) answers `404` `Recording not found`.

Whether a call was recorded: `recording` in `GET /reports/voice` and in the `call_notification` hangup event.

Requires an API key with the `voice` scope.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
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
    api_instance = parinfinity.VoiceApi(api_client)
    call_id = '7f00a920-7c0d-47c4-a0f7-d4bf45b7714f' # str | Letters, digits and `@ . _ : + -`, 6 to 128 characters. A trailing `.mp3` is ignored.
    var_date = '19-11-2026' # str | The call's start day (UTC), `DD-MM-YYYY`; that day and the day before are searched. Without it, the last 3 days are searched. Send it for older calls.  (optional)

    try:
        # Download a call recording
        api_response = api_instance.get_call_recording(call_id, var_date=var_date)
        print("The response of VoiceApi->get_call_recording:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VoiceApi->get_call_recording: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **call_id** | **str**| Letters, digits and &#x60;@ . _ : + -&#x60;, 6 to 128 characters. A trailing &#x60;.mp3&#x60; is ignored. | 
 **var_date** | **str**| The call&#39;s start day (UTC), &#x60;DD-MM-YYYY&#x60;; that day and the day before are searched. Without it, the last 3 days are searched. Send it for older calls.  | [optional] 

### Return type

**bytes**

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: audio/mpeg, audio/wav, application/octet-stream, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The recording file. Recordings are MP3 today, but the format may change: read the &#x60;Content-Type&#x60; header (and the file name&#39;s extension) instead of assuming MP3. A successful answer always has an audio type (or &#x60;application/octet-stream&#x60; for an unknown format); every error answers &#x60;application/json&#x60;.  |  * Content-Type - The file&#39;s audio type, e.g. &#x60;audio/mpeg&#x60; (MP3) or &#x60;audio/wav&#x60; (WAV). <br>  * Content-Disposition - &#x60;attachment; filename&#x3D;&lt;start YYYYMMDD_HHMMSS&gt;_&lt;extension&gt;_&lt;caller&gt;_&lt;callee&gt;.&lt;file extension&gt;&#x60; <br>  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | &#x60;Recording not found&#x60;, or &#x60;Recording not ready yet&#x60; (the call ended moments ago and the file is still being uploaded; retry after the &#x60;Retry-After&#x60; seconds).  |  * Retry-After - Only with &#x60;Recording not ready yet&#x60;. Seconds to wait before trying again. <br>  |
**405** | Method Not Allowed |  -  |
**422** | Unprocessable Entity |  -  |
**429** | Too Many Requests |  -  |
**503** | Service Unavailable |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **make_voice_call**
> PostVoiceCall make_voice_call(make_voice_call_request)

Make a Voice call

Start a voice call on any number in the world.

The response contains `originate_call_id`. It is also sent in the call's `call_notification`
webhooks and can be used to download the recording with `GET /call/recording/{call_id}/`.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.make_voice_call_request import MakeVoiceCallRequest
from parinfinity.models.post_voice_call import PostVoiceCall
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
    api_instance = parinfinity.VoiceApi(api_client)
    make_voice_call_request = parinfinity.MakeVoiceCallRequest() # MakeVoiceCallRequest | 

    try:
        # Make a Voice call
        api_response = api_instance.make_voice_call(make_voice_call_request)
        print("The response of VoiceApi->make_voice_call:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VoiceApi->make_voice_call: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **make_voice_call_request** | [**MakeVoiceCallRequest**](MakeVoiceCallRequest.md)|  | 

### Return type

[**PostVoiceCall**](PostVoiceCall.md)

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
**402** | Payment Required |  -  |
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

