# parinfinity.AccountApi

All URIs are relative to *https://api.par-infinity.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**client_balance**](AccountApi.md#client_balance) | **GET** /balance/ | Get Balance
[**client_kyc**](AccountApi.md#client_kyc) | **GET** /kyc/{kyc_id}/ | Get KYC
[**client_kyc_documents**](AccountApi.md#client_kyc_documents) | **POST** /kyc/documents/ | Attach Document
[**client_kycs**](AccountApi.md#client_kycs) | **GET** /kyc/ | Get KYC&#39;s
[**client_kycs_post**](AccountApi.md#client_kycs_post) | **POST** /kyc/ | Create KYC
[**kyc_types**](AccountApi.md#kyc_types) | **GET** /kyc/types/ | Get KYC Types
[**sms_reports**](AccountApi.md#sms_reports) | **GET** /reports/sms/ | Get SMS Reports
[**voice_reports**](AccountApi.md#voice_reports) | **GET** /reports/voice/ | Get Voice Reports


# **client_balance**
> Balance client_balance()

Get Balance

Get your current balance


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.balance import Balance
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
    api_instance = parinfinity.AccountApi(api_client)

    try:
        # Get Balance
        api_response = api_instance.client_balance()
        print("The response of AccountApi->client_balance:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->client_balance: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**Balance**](Balance.md)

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

# **client_kyc**
> GetClientKYC client_kyc(kyc_id)

Get KYC

Returns KYC information for particular KYC. An unknown ID answers `200` with an empty `data` object.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_client_kyc import GetClientKYC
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
    api_instance = parinfinity.AccountApi(api_client)
    kyc_id = 'kyc_id_example' # str | Unique ID of the KYC

    try:
        # Get KYC
        api_response = api_instance.client_kyc(kyc_id)
        print("The response of AccountApi->client_kyc:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->client_kyc: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **kyc_id** | **str**| Unique ID of the KYC | 

### Return type

[**GetClientKYC**](GetClientKYC.md)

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

# **client_kyc_documents**
> UploadKYCDocumentResponse client_kyc_documents(media_file, media_name, kyc_id, kyc_doc_type)

Attach Document

Attach KYC documents to the KYC record


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.upload_kyc_document_response import UploadKYCDocumentResponse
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
    api_instance = parinfinity.AccountApi(api_client)
    media_file = None # bytes | 
    media_name = 'media_name_example' # str | 
    kyc_id = 'kyc_id_example' # str | 
    kyc_doc_type = 'kyc_doc_type_example' # str | 

    try:
        # Attach Document
        api_response = api_instance.client_kyc_documents(media_file, media_name, kyc_id, kyc_doc_type)
        print("The response of AccountApi->client_kyc_documents:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->client_kyc_documents: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **media_file** | **bytes**|  | 
 **media_name** | **str**|  | 
 **kyc_id** | **str**|  | 
 **kyc_doc_type** | **str**|  | 

### Return type

[**UploadKYCDocumentResponse**](UploadKYCDocumentResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: multipart/form-data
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

# **client_kycs**
> GetClientKYCs client_kycs(page_number=page_number, page_size=page_size)

Get KYC's

Returns a list of KYC's


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_client_kycs import GetClientKYCs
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
    api_instance = parinfinity.AccountApi(api_client)
    page_number = 1 # int | Page number, starting at 1 (optional) (default to 1)
    page_size = 10 # int | Items per page (optional) (default to 10)

    try:
        # Get KYC's
        api_response = api_instance.client_kycs(page_number=page_number, page_size=page_size)
        print("The response of AccountApi->client_kycs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->client_kycs: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_number** | **int**| Page number, starting at 1 | [optional] [default to 1]
 **page_size** | **int**| Items per page | [optional] [default to 10]

### Return type

[**GetClientKYCs**](GetClientKYCs.md)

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

# **client_kycs_post**
> CreateKYCResponse client_kycs_post(create_kyc_request)

Create KYC

Create a new KYC. The fields needed depend on `kyc_type`. Countries are country names, as in the portal's lists.
A missing or wrong field answers `403` with the reason.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.create_kyc_request import CreateKYCRequest
from parinfinity.models.create_kyc_response import CreateKYCResponse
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
    api_instance = parinfinity.AccountApi(api_client)
    create_kyc_request = parinfinity.CreateKYCRequest() # CreateKYCRequest | 

    try:
        # Create KYC
        api_response = api_instance.client_kycs_post(create_kyc_request)
        print("The response of AccountApi->client_kycs_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->client_kycs_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_kyc_request** | [**CreateKYCRequest**](CreateKYCRequest.md)|  | 

### Return type

[**CreateKYCResponse**](CreateKYCResponse.md)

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

# **kyc_types**
> GetKycTypes kyc_types()

Get KYC Types

Returns list of KYC Types Available


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_kyc_types import GetKycTypes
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
    api_instance = parinfinity.AccountApi(api_client)

    try:
        # Get KYC Types
        api_response = api_instance.kyc_types()
        print("The response of AccountApi->kyc_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->kyc_types: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**GetKycTypes**](GetKycTypes.md)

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

# **sms_reports**
> GetSMSReports sms_reports(page_number=page_number, page_size=page_size, sort=sort, start_date=start_date, end_date=end_date, country_code=country_code, source=source, destination=destination, direction=direction)

Get SMS Reports

Get SMS EDR


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_sms_reports import GetSMSReports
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
    api_instance = parinfinity.AccountApi(api_client)
    page_number = 1 # int | Page number, starting at 1 (optional) (default to 1)
    page_size = 10 # int | Items per page (optional) (default to 10)
    sort = 'country_code,destination' # str | One or more of `country_code`, `source`, `destination` and `direction`, separated by commas. A `-` before a field sorts descending. (optional)
    start_date = '01-01-2026' # str | First UTC day, DD-MM-YYYY. Default: 30 days before `end_date`. (optional)
    end_date = '01-01-2026' # str | Last UTC day, DD-MM-YYYY. Default: today. (optional)
    country_code = '1' # str | Filter by Country Code (optional)
    source = 'Test' # str | Filter by Source Address (optional)
    destination = '15559281231' # str | Filter by Destination (optional)
    direction = 'direction_example' # str | Filter by Direction (optional)

    try:
        # Get SMS Reports
        api_response = api_instance.sms_reports(page_number=page_number, page_size=page_size, sort=sort, start_date=start_date, end_date=end_date, country_code=country_code, source=source, destination=destination, direction=direction)
        print("The response of AccountApi->sms_reports:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->sms_reports: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_number** | **int**| Page number, starting at 1 | [optional] [default to 1]
 **page_size** | **int**| Items per page | [optional] [default to 10]
 **sort** | **str**| One or more of &#x60;country_code&#x60;, &#x60;source&#x60;, &#x60;destination&#x60; and &#x60;direction&#x60;, separated by commas. A &#x60;-&#x60; before a field sorts descending. | [optional] 
 **start_date** | **str**| First UTC day, DD-MM-YYYY. Default: 30 days before &#x60;end_date&#x60;. | [optional] 
 **end_date** | **str**| Last UTC day, DD-MM-YYYY. Default: today. | [optional] 
 **country_code** | **str**| Filter by Country Code | [optional] 
 **source** | **str**| Filter by Source Address | [optional] 
 **destination** | **str**| Filter by Destination | [optional] 
 **direction** | **str**| Filter by Direction | [optional] 

### Return type

[**GetSMSReports**](GetSMSReports.md)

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

# **voice_reports**
> GetVoiceReports voice_reports(start_date, end_date, page_number=page_number, page_size=page_size, page=page, limit=limit, start=start, end=end, country_code=country_code, source=source, destination=destination, direction=direction, source_ip=source_ip, caller=caller, callee=callee, call_direction=call_direction)

Get Voice Reports

Get a newest-first page of voice CDRs from the current or legacy report backend.
`start_date` and `end_date` are inclusive and may span at most 31 days.
A response contains at most 100 entries. Legacy parameter aliases remain accepted
for backward compatibility.

Each call has `call_id` and `recording` (`true` if the call was recorded); download a recording with
`GET /call/recording/{call_id}/`.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_voice_reports import GetVoiceReports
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
    api_instance = parinfinity.AccountApi(api_client)
    start_date = '01-01-2026' # str | Inclusive UTC start date.
    end_date = '31-01-2026' # str | Inclusive UTC end date; the range cannot exceed 31 days.
    page_number = 1 # int | Page number, starting at 1 (optional) (default to 1)
    page_size = 10 # int | Items per page (optional) (default to 10)
    page = 56 # int | Backward-compatible alias of `page_number`. (optional)
    limit = 56 # int | Backward-compatible alias of `page_size`. (optional)
    start = 'start_example' # str | Backward-compatible alias of `start_date`. (optional)
    end = 'end_example' # str | Backward-compatible alias of `end_date`. (optional)
    country_code = '1' # str | Filter by called-number country or area code. (optional)
    source = '441111111111' # str | Filter by caller number. Current reports use an exact match; legacy reports use a contains match. (optional)
    destination = '15559281231' # str | Filter by called number. Current reports use an exact match; legacy reports use a contains match. (optional)
    direction = 'direction_example' # str | Filter by Direction (optional)
    source_ip = '192.0.2.10' # str | Filter by caller IP. This filter applies to legacy reports only. (optional)
    caller = 'caller_example' # str | Backward-compatible alias of `source`. (optional)
    callee = 'callee_example' # str | Backward-compatible alias of `destination`. (optional)
    call_direction = 'call_direction_example' # str | Backward-compatible alias of `direction`. (optional)

    try:
        # Get Voice Reports
        api_response = api_instance.voice_reports(start_date, end_date, page_number=page_number, page_size=page_size, page=page, limit=limit, start=start, end=end, country_code=country_code, source=source, destination=destination, direction=direction, source_ip=source_ip, caller=caller, callee=callee, call_direction=call_direction)
        print("The response of AccountApi->voice_reports:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->voice_reports: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **start_date** | **str**| Inclusive UTC start date. | 
 **end_date** | **str**| Inclusive UTC end date; the range cannot exceed 31 days. | 
 **page_number** | **int**| Page number, starting at 1 | [optional] [default to 1]
 **page_size** | **int**| Items per page | [optional] [default to 10]
 **page** | **int**| Backward-compatible alias of &#x60;page_number&#x60;. | [optional] 
 **limit** | **int**| Backward-compatible alias of &#x60;page_size&#x60;. | [optional] 
 **start** | **str**| Backward-compatible alias of &#x60;start_date&#x60;. | [optional] 
 **end** | **str**| Backward-compatible alias of &#x60;end_date&#x60;. | [optional] 
 **country_code** | **str**| Filter by called-number country or area code. | [optional] 
 **source** | **str**| Filter by caller number. Current reports use an exact match; legacy reports use a contains match. | [optional] 
 **destination** | **str**| Filter by called number. Current reports use an exact match; legacy reports use a contains match. | [optional] 
 **direction** | **str**| Filter by Direction | [optional] 
 **source_ip** | **str**| Filter by caller IP. This filter applies to legacy reports only. | [optional] 
 **caller** | **str**| Backward-compatible alias of &#x60;source&#x60;. | [optional] 
 **callee** | **str**| Backward-compatible alias of &#x60;destination&#x60;. | [optional] 
 **call_direction** | **str**| Backward-compatible alias of &#x60;direction&#x60;. | [optional] 

### Return type

[**GetVoiceReports**](GetVoiceReports.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Paginated voice CDR response. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not Found |  -  |
**405** | Method Not Allowed |  -  |
**422** | Unprocessable Entity |  -  |
**429** | Too Many Requests |  -  |
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

