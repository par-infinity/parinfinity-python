# parinfinity.WhatsAppApi

All URIs are relative to *https://api.par-infinity.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**send_whatsapp_message**](WhatsAppApi.md#send_whatsapp_message) | **POST** /whatsapp/send/ | Send a WhatsApp message
[**whatsapp_business**](WhatsAppApi.md#whatsapp_business) | **GET** /whatsapp/business/{business_id}/ | Get a WhatsApp business
[**whatsapp_businesses**](WhatsAppApi.md#whatsapp_businesses) | **GET** /whatsapp/business/ | List WhatsApp businesses
[**whatsapp_interactive**](WhatsAppApi.md#whatsapp_interactive) | **GET** /whatsapp/interactive/{interactive_id}/ | Get an interactive message
[**whatsapp_interactives**](WhatsAppApi.md#whatsapp_interactives) | **GET** /whatsapp/interactives/ | List interactive messages
[**whatsapp_message_status**](WhatsAppApi.md#whatsapp_message_status) | **GET** /whatsapp/status/ | Get the status of a WhatsApp message
[**whatsapp_number**](WhatsAppApi.md#whatsapp_number) | **GET** /whatsapp/number/{number_id}/ | Get a WhatsApp number
[**whatsapp_numbers**](WhatsAppApi.md#whatsapp_numbers) | **GET** /whatsapp/numbers/ | List WhatsApp numbers
[**whatsapp_template**](WhatsAppApi.md#whatsapp_template) | **GET** /whatsapp/template/{template_id}/ | Get a WhatsApp template
[**whatsapp_templates**](WhatsAppApi.md#whatsapp_templates) | **GET** /whatsapp/templates/ | List WhatsApp templates


# **send_whatsapp_message**
> SendWhatsappMessageResponse send_whatsapp_message(send_whatsapp_message_request)

Send a WhatsApp message

Send one WhatsApp message from one of your WhatsApp numbers. The API key needs the **whatsapp** scope, and your main
KYC must be completed.

What to send depends on `message_type`:

- `text`: `message`, and optionally `preview_url`.
- `location`: `longitude` and `latitude`, and optionally `location_name` and `location_address`.
- `image`, `video`, `document`, `audio`, `sticker`: `media_id` or `link`, and for a document optionally `filename`.
- `template`: `template_id`, and what the template needs: `header_variable` (text header with a variable), `media_id` or `link` (image, video or document header) and optionally `filename` (document), `longitude` and `latitude` and optionally `location_name` and `location_address` (location header), `body_variables`, `url_variable` (button link with a variable).
- `interactive`: `interactive_id`.

The answer is `200` also when WhatsApp refused the message: check `status` (`sent` or `failed`). A number that opted
out of your WhatsApp messages, a country blocked in your WhatsApp rates, an account without active WhatsApp and a
reached spending limit answer `403`. An unknown `from` number answers `405`.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.send_whatsapp_message_request import SendWhatsappMessageRequest
from parinfinity.models.send_whatsapp_message_response import SendWhatsappMessageResponse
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
    api_instance = parinfinity.WhatsAppApi(api_client)
    send_whatsapp_message_request = {"message_type":"text","from":"15551234567","to":"12025550123","message":"Hello"} # SendWhatsappMessageRequest | 

    try:
        # Send a WhatsApp message
        api_response = api_instance.send_whatsapp_message(send_whatsapp_message_request)
        print("The response of WhatsAppApi->send_whatsapp_message:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsAppApi->send_whatsapp_message: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **send_whatsapp_message_request** | [**SendWhatsappMessageRequest**](SendWhatsappMessageRequest.md)|  | 

### Return type

[**SendWhatsappMessageResponse**](SendWhatsappMessageResponse.md)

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

# **whatsapp_business**
> ListWhatsappBusinessesResponse whatsapp_business(business_id)

Get a WhatsApp business

Returns one WhatsApp Business account, as a list with one entry. An unknown ID answers `200` with an empty `data` list.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.list_whatsapp_businesses_response import ListWhatsappBusinessesResponse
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
    api_instance = parinfinity.WhatsAppApi(api_client)
    business_id = 'business_id_example' # str | `business_id` from **List WhatsApp businesses**

    try:
        # Get a WhatsApp business
        api_response = api_instance.whatsapp_business(business_id)
        print("The response of WhatsAppApi->whatsapp_business:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsAppApi->whatsapp_business: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **business_id** | **str**| &#x60;business_id&#x60; from **List WhatsApp businesses** | 

### Return type

[**ListWhatsappBusinessesResponse**](ListWhatsappBusinessesResponse.md)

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

# **whatsapp_businesses**
> ListWhatsappBusinessesResponse whatsapp_businesses()

List WhatsApp businesses

Returns your WhatsApp Business accounts. The API key needs the **whatsapp** scope.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.list_whatsapp_businesses_response import ListWhatsappBusinessesResponse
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
    api_instance = parinfinity.WhatsAppApi(api_client)

    try:
        # List WhatsApp businesses
        api_response = api_instance.whatsapp_businesses()
        print("The response of WhatsAppApi->whatsapp_businesses:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsAppApi->whatsapp_businesses: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ListWhatsappBusinessesResponse**](ListWhatsappBusinessesResponse.md)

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

# **whatsapp_interactive**
> GetWhatsappInteractiveResponse whatsapp_interactive(interactive_id)

Get an interactive message

Returns one interactive message with its content (`interactive`), as a list with one entry. An unknown ID answers `200` with an empty `data` list.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_whatsapp_interactive_response import GetWhatsappInteractiveResponse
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
    api_instance = parinfinity.WhatsAppApi(api_client)
    interactive_id = 'interactive_id_example' # str | `interactive_id` from **List interactive messages**

    try:
        # Get an interactive message
        api_response = api_instance.whatsapp_interactive(interactive_id)
        print("The response of WhatsAppApi->whatsapp_interactive:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsAppApi->whatsapp_interactive: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **interactive_id** | **str**| &#x60;interactive_id&#x60; from **List interactive messages** | 

### Return type

[**GetWhatsappInteractiveResponse**](GetWhatsappInteractiveResponse.md)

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

# **whatsapp_interactives**
> ListWhatsappInteractivesResponse whatsapp_interactives()

List interactive messages

Returns your saved interactive messages, without their content. The API key needs the **whatsapp** scope.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.list_whatsapp_interactives_response import ListWhatsappInteractivesResponse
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
    api_instance = parinfinity.WhatsAppApi(api_client)

    try:
        # List interactive messages
        api_response = api_instance.whatsapp_interactives()
        print("The response of WhatsAppApi->whatsapp_interactives:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsAppApi->whatsapp_interactives: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ListWhatsappInteractivesResponse**](ListWhatsappInteractivesResponse.md)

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

# **whatsapp_message_status**
> GetWhatsappMessageStatusResponse whatsapp_message_status(message_id)

Get the status of a WhatsApp message

Returns one message, as a list with one entry. The API key needs the **whatsapp** or the **sms** scope.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_whatsapp_message_status_response import GetWhatsappMessageStatusResponse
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
    api_instance = parinfinity.WhatsAppApi(api_client)
    message_id = '0b7f2c3e-6a41-4c2d-9d55-2f1e8a7b9c10' # str | `id` or `wa_id` from **Send a WhatsApp message**

    try:
        # Get the status of a WhatsApp message
        api_response = api_instance.whatsapp_message_status(message_id)
        print("The response of WhatsAppApi->whatsapp_message_status:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsAppApi->whatsapp_message_status: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **message_id** | **str**| &#x60;id&#x60; or &#x60;wa_id&#x60; from **Send a WhatsApp message** | 

### Return type

[**GetWhatsappMessageStatusResponse**](GetWhatsappMessageStatusResponse.md)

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

# **whatsapp_number**
> ListWhatsappNumbersResponse whatsapp_number(number_id)

Get a WhatsApp number

Returns one WhatsApp number, as a list with one entry. An unknown ID answers `200` with an empty `data` list.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.list_whatsapp_numbers_response import ListWhatsappNumbersResponse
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
    api_instance = parinfinity.WhatsAppApi(api_client)
    number_id = 'number_id_example' # str | `phone_number_id` from **List WhatsApp numbers**

    try:
        # Get a WhatsApp number
        api_response = api_instance.whatsapp_number(number_id)
        print("The response of WhatsAppApi->whatsapp_number:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsAppApi->whatsapp_number: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **number_id** | **str**| &#x60;phone_number_id&#x60; from **List WhatsApp numbers** | 

### Return type

[**ListWhatsappNumbersResponse**](ListWhatsappNumbersResponse.md)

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

# **whatsapp_numbers**
> ListWhatsappNumbersResponse whatsapp_numbers()

List WhatsApp numbers

Returns your WhatsApp numbers. The API key needs the **whatsapp** scope.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.list_whatsapp_numbers_response import ListWhatsappNumbersResponse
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
    api_instance = parinfinity.WhatsAppApi(api_client)

    try:
        # List WhatsApp numbers
        api_response = api_instance.whatsapp_numbers()
        print("The response of WhatsAppApi->whatsapp_numbers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsAppApi->whatsapp_numbers: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ListWhatsappNumbersResponse**](ListWhatsappNumbersResponse.md)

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

# **whatsapp_template**
> GetWhatsappTemplateResponse whatsapp_template(template_id)

Get a WhatsApp template

Returns one template with its content (`components`), as a list with one entry. An unknown ID answers `200` with an empty `data` list.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_whatsapp_template_response import GetWhatsappTemplateResponse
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
    api_instance = parinfinity.WhatsAppApi(api_client)
    template_id = 'template_id_example' # str | `template_id` from **List WhatsApp templates**

    try:
        # Get a WhatsApp template
        api_response = api_instance.whatsapp_template(template_id)
        print("The response of WhatsAppApi->whatsapp_template:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsAppApi->whatsapp_template: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **template_id** | **str**| &#x60;template_id&#x60; from **List WhatsApp templates** | 

### Return type

[**GetWhatsappTemplateResponse**](GetWhatsappTemplateResponse.md)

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

# **whatsapp_templates**
> ListWhatsappTemplatesResponse whatsapp_templates()

List WhatsApp templates

Returns your WhatsApp message templates, without their content. The API key needs the **whatsapp** scope.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.list_whatsapp_templates_response import ListWhatsappTemplatesResponse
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
    api_instance = parinfinity.WhatsAppApi(api_client)

    try:
        # List WhatsApp templates
        api_response = api_instance.whatsapp_templates()
        print("The response of WhatsAppApi->whatsapp_templates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WhatsAppApi->whatsapp_templates: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ListWhatsappTemplatesResponse**](ListWhatsappTemplatesResponse.md)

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

