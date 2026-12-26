# parinfinity.MediaApi

All URIs are relative to *https://api.par-infinity.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**client_media**](MediaApi.md#client_media) | **GET** /media/ | List media


# **client_media**
> ListMediaResponse client_media()

List media

Returns the files of your Media Center. Use `media_id` as an attachment in **Send an email**. The API key needs the
**whatsapp** or the **mail** scope.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.list_media_response import ListMediaResponse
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
    api_instance = parinfinity.MediaApi(api_client)

    try:
        # List media
        api_response = api_instance.client_media()
        print("The response of MediaApi->client_media:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MediaApi->client_media: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ListMediaResponse**](ListMediaResponse.md)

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

