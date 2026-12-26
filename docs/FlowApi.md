# parinfinity.FlowApi

All URIs are relative to *https://api.par-infinity.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**execute_flow**](FlowApi.md#execute_flow) | **POST** /flow/{flow_id}/ | Start a flow


# **execute_flow**
> ExecuteFlowResponse execute_flow(flow_id, request_body)

Start a flow

Start one of your flows. The JSON object you send becomes the flow's variables. The flow runs in the background: the
answer says that it was started, not that it finished. The API key needs the **flow_builder** scope, and your main KYC
must be completed.

A flow that is switched off answers `200` with `status` `disabled` and is not started.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.execute_flow_response import ExecuteFlowResponse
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
    api_instance = parinfinity.FlowApi(api_client)
    flow_id = 'flow_id_example' # str | The flow's ID: the last part of the URL shown in the flow builder
    request_body = None # Dict[str, object] | 

    try:
        # Start a flow
        api_response = api_instance.execute_flow(flow_id, request_body)
        print("The response of FlowApi->execute_flow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FlowApi->execute_flow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **flow_id** | **str**| The flow&#39;s ID: the last part of the URL shown in the flow builder | 
 **request_body** | [**Dict[str, object]**](object.md)|  | 

### Return type

[**ExecuteFlowResponse**](ExecuteFlowResponse.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

