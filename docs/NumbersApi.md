# parinfinity.NumbersApi

All URIs are relative to *https://api.par-infinity.com/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**inbound_categories**](NumbersApi.md#inbound_categories) | **GET** /inbound/categories/ | Get Categories
[**inbound_countries**](NumbersApi.md#inbound_countries) | **GET** /inbound/countries/ | Get Countries
[**inbound_country**](NumbersApi.md#inbound_country) | **GET** /inbound/countries/{country_id}/ | Get Country
[**inbound_destination**](NumbersApi.md#inbound_destination) | **GET** /inbound/destinations/{destination_id}/ | Get Destination
[**inbound_destinations**](NumbersApi.md#inbound_destinations) | **GET** /inbound/destinations/ | Get Destinations
[**inbound_number**](NumbersApi.md#inbound_number) | **GET** /inbound/numbers/{number_id}/ | Get Number
[**inbound_number_patch**](NumbersApi.md#inbound_number_patch) | **PATCH** /inbound/numbers/{number_id}/ | Update Number
[**inbound_number_release**](NumbersApi.md#inbound_number_release) | **DELETE** /inbound/numbers/{number_id}/ | Release Number
[**inbound_numbers**](NumbersApi.md#inbound_numbers) | **GET** /inbound/numbers/ | Get Numbers
[**inbound_order**](NumbersApi.md#inbound_order) | **GET** /inbound/orders/{order_id}/ | Get Order
[**inbound_orders**](NumbersApi.md#inbound_orders) | **GET** /inbound/orders/ | Get Orders
[**inbound_package**](NumbersApi.md#inbound_package) | **GET** /inbound/packages/{package_id}/ | Get Package
[**inbound_packages**](NumbersApi.md#inbound_packages) | **GET** /inbound/packages/ | Get Packages
[**inbound_trunk_create**](NumbersApi.md#inbound_trunk_create) | **POST** /inbound/trunks/ | Create Inbound Trunk
[**inbound_trunk_delete**](NumbersApi.md#inbound_trunk_delete) | **DELETE** /inbound/trunks/{trunk_id}/ | Delete Inbound Trunk
[**inbound_trunk_get**](NumbersApi.md#inbound_trunk_get) | **GET** /inbound/trunks/{trunk_id}/ | Get Inbound Trunk
[**inbound_trunk_update**](NumbersApi.md#inbound_trunk_update) | **PATCH** /inbound/trunks/{trunk_id}/ | Update Inbound Trunk
[**inbound_trunks_list**](NumbersApi.md#inbound_trunks_list) | **GET** /inbound/trunks/ | List Inbound Trunks
[**inbound_types**](NumbersApi.md#inbound_types) | **GET** /inbound/types/ | Get Types
[**post_inbound_orders**](NumbersApi.md#post_inbound_orders) | **POST** /inbound/orders/ | Create Order


# **inbound_categories**
> GetInboundCategories inbound_categories()

Get Categories

Returns Categories available for Numbers.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_categories import GetInboundCategories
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
    api_instance = parinfinity.NumbersApi(api_client)

    try:
        # Get Categories
        api_response = api_instance.inbound_categories()
        print("The response of NumbersApi->inbound_categories:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_categories: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**GetInboundCategories**](GetInboundCategories.md)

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

# **inbound_countries**
> GetInboundCountriesResponse inbound_countries()

Get Countries

Returns a list of countries where virtual numbers are available.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_countries_response import GetInboundCountriesResponse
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
    api_instance = parinfinity.NumbersApi(api_client)

    try:
        # Get Countries
        api_response = api_instance.inbound_countries()
        print("The response of NumbersApi->inbound_countries:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_countries: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**GetInboundCountriesResponse**](GetInboundCountriesResponse.md)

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

# **inbound_country**
> GetInboundCountryResponse inbound_country(country_id)

Get Country

Returns country information for the specified country id. An unknown ID answers `200` with an empty `data` object.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_country_response import GetInboundCountryResponse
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
    api_instance = parinfinity.NumbersApi(api_client)
    country_id = 'country_id_example' # str | Unique ID of the country

    try:
        # Get Country
        api_response = api_instance.inbound_country(country_id)
        print("The response of NumbersApi->inbound_country:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_country: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **country_id** | **str**| Unique ID of the country | 

### Return type

[**GetInboundCountryResponse**](GetInboundCountryResponse.md)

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

# **inbound_destination**
> GetInboundDestination inbound_destination(destination_id)

Get Destination

Returns destination information for the specified destination id. An unknown ID answers `200` with an empty `data` object.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_destination import GetInboundDestination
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
    api_instance = parinfinity.NumbersApi(api_client)
    destination_id = 'destination_id_example' # str | Unique ID of the destination

    try:
        # Get Destination
        api_response = api_instance.inbound_destination(destination_id)
        print("The response of NumbersApi->inbound_destination:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_destination: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **destination_id** | **str**| Unique ID of the destination | 

### Return type

[**GetInboundDestination**](GetInboundDestination.md)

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

# **inbound_destinations**
> GetInboundDestinations inbound_destinations(page_number=page_number, page_size=page_size, name=name, destination_type=destination_type, country_id=country_id)

Get Destinations

Returns Destinations for Numbers.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_destinations import GetInboundDestinations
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
    api_instance = parinfinity.NumbersApi(api_client)
    page_number = 1 # int | Page number, starting at 1 (optional) (default to 1)
    page_size = 10 # int | Items per page (optional) (default to 10)
    name = 'Aachen' # str | Filter by destination name (optional)
    destination_type = 'toll_free' # str | Filter by destination type (optional)
    country_id = '98c0e625-a96a-495e-a4eb-da26d5e75a2c' # str | Filter by country id (optional)

    try:
        # Get Destinations
        api_response = api_instance.inbound_destinations(page_number=page_number, page_size=page_size, name=name, destination_type=destination_type, country_id=country_id)
        print("The response of NumbersApi->inbound_destinations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_destinations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_number** | **int**| Page number, starting at 1 | [optional] [default to 1]
 **page_size** | **int**| Items per page | [optional] [default to 10]
 **name** | **str**| Filter by destination name | [optional] 
 **destination_type** | **str**| Filter by destination type | [optional] 
 **country_id** | **str**| Filter by country id | [optional] 

### Return type

[**GetInboundDestinations**](GetInboundDestinations.md)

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

# **inbound_number**
> GetInboundNumber inbound_number(number_id)

Get Number

Get details of specific number. An unknown ID answers `200` with an empty `data` object.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_number import GetInboundNumber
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
    api_instance = parinfinity.NumbersApi(api_client)
    number_id = 'number_id_example' # str | Unique ID of the Number

    try:
        # Get Number
        api_response = api_instance.inbound_number(number_id)
        print("The response of NumbersApi->inbound_number:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_number: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **number_id** | **str**| Unique ID of the Number | 

### Return type

[**GetInboundNumber**](GetInboundNumber.md)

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

# **inbound_number_patch**
> UpdateNumberResponse inbound_number_patch(number_id, update_number_request)

Update Number

Update where the number's incoming calls go. The change is applied to the call routing straight away, the same
as saving the number on the Numbers page (office hours set on the page are kept; SMS routing and status are not
changed).

- `extension`, `ring_group`, `ivr`: your PBX's extension number, ring group ID or IVR menu ID.
- `number`: the number to forward calls to (digits only).
- `inbound_trunk`: the `trunk_id` of one of your inbound trunks (`GET /inbound/trunks/`).
- `ip`: the `trunk_id` of an inbound trunk, or (older form) an IPv4 address: an equivalent inbound trunk is then
  created for it.

`flow` and an empty type are not accepted (`422`): calls must go to a destination. A number with office hours
can only forward to `extension`, `ring_group`, `ivr` or `number`; turn the office hours off on the Numbers page
first. A destination that cannot be used answers `422` with the reason.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.update_number_request import UpdateNumberRequest
from parinfinity.models.update_number_response import UpdateNumberResponse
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
    api_instance = parinfinity.NumbersApi(api_client)
    number_id = 'number_id_example' # str | Unique ID of the Number
    update_number_request = parinfinity.UpdateNumberRequest() # UpdateNumberRequest | 

    try:
        # Update Number
        api_response = api_instance.inbound_number_patch(number_id, update_number_request)
        print("The response of NumbersApi->inbound_number_patch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_number_patch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **number_id** | **str**| Unique ID of the Number | 
 **update_number_request** | [**UpdateNumberRequest**](UpdateNumberRequest.md)|  | 

### Return type

[**UpdateNumberResponse**](UpdateNumberResponse.md)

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
**422** | Unprocessable Entity |  -  |
**429** | Too Many Requests |  -  |
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **inbound_number_release**
> ReleaseNumberResponse inbound_number_release(number_id)

Release Number

Release a number from your account, the same as **Delete** on the portal's Numbers page: calls and SMS to it stop
straight away, it is removed from your PBX and returned to stock, and a cancellation charge applies by your
account's number policy (bundle numbers: none). This cannot be undone.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.release_number_response import ReleaseNumberResponse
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
    api_instance = parinfinity.NumbersApi(api_client)
    number_id = 'number_id_example' # str | Unique ID of the Number

    try:
        # Release Number
        api_response = api_instance.inbound_number_release(number_id)
        print("The response of NumbersApi->inbound_number_release:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_number_release: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **number_id** | **str**| Unique ID of the Number | 

### Return type

[**ReleaseNumberResponse**](ReleaseNumberResponse.md)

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

# **inbound_numbers**
> GetInboundNumbers inbound_numbers(page_number=page_number, page_size=page_size, destination_id=destination_id)

Get Numbers

Get List of Numbers


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_numbers import GetInboundNumbers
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
    api_instance = parinfinity.NumbersApi(api_client)
    page_number = 1 # int | Page number, starting at 1 (optional) (default to 1)
    page_size = 10 # int | Items per page (optional) (default to 10)
    destination_id = 'destination_id_example' # str | Filter by destination id (optional)

    try:
        # Get Numbers
        api_response = api_instance.inbound_numbers(page_number=page_number, page_size=page_size, destination_id=destination_id)
        print("The response of NumbersApi->inbound_numbers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_numbers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_number** | **int**| Page number, starting at 1 | [optional] [default to 1]
 **page_size** | **int**| Items per page | [optional] [default to 10]
 **destination_id** | **str**| Filter by destination id | [optional] 

### Return type

[**GetInboundNumbers**](GetInboundNumbers.md)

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

# **inbound_order**
> GetInboundOrder inbound_order(order_id)

Get Order

Get details of specific order. An unknown ID answers `200` with an empty `data` object.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_order import GetInboundOrder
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
    api_instance = parinfinity.NumbersApi(api_client)
    order_id = 'order_id_example' # str | Unique ID of the Order

    try:
        # Get Order
        api_response = api_instance.inbound_order(order_id)
        print("The response of NumbersApi->inbound_order:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_order: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **order_id** | **str**| Unique ID of the Order | 

### Return type

[**GetInboundOrder**](GetInboundOrder.md)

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

# **inbound_orders**
> GetInboundOrders inbound_orders(page_number=page_number, page_size=page_size)

Get Orders

Get List of Orders


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_orders import GetInboundOrders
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
    api_instance = parinfinity.NumbersApi(api_client)
    page_number = 1 # int | Page number, starting at 1 (optional) (default to 1)
    page_size = 10 # int | Items per page (optional) (default to 10)

    try:
        # Get Orders
        api_response = api_instance.inbound_orders(page_number=page_number, page_size=page_size)
        print("The response of NumbersApi->inbound_orders:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_orders: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_number** | **int**| Page number, starting at 1 | [optional] [default to 1]
 **page_size** | **int**| Items per page | [optional] [default to 10]

### Return type

[**GetInboundOrders**](GetInboundOrders.md)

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

# **inbound_package**
> GetInboundPackage inbound_package(package_id)

Get Package

Returns package information for the specified package id. An unknown ID answers `200` with an empty `data` object.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_package import GetInboundPackage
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
    api_instance = parinfinity.NumbersApi(api_client)
    package_id = 'package_id_example' # str | Unique ID of the package

    try:
        # Get Package
        api_response = api_instance.inbound_package(package_id)
        print("The response of NumbersApi->inbound_package:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_package: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **package_id** | **str**| Unique ID of the package | 

### Return type

[**GetInboundPackage**](GetInboundPackage.md)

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

# **inbound_packages**
> GetInboundPackages inbound_packages(page_number=page_number, page_size=page_size, destination_id=destination_id, category_id=category_id, country_id=country_id)

Get Packages

Get List of Inbound Number Packages


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_packages import GetInboundPackages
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
    api_instance = parinfinity.NumbersApi(api_client)
    page_number = 1 # int | Page number, starting at 1 (optional) (default to 1)
    page_size = 10 # int | Items per page (optional) (default to 10)
    destination_id = 'b48a8a9d-0c76-46f1-9348-c988953e51d8' # str | Filter by destination id (optional)
    category_id = '235cd147-0cd7-454a-aff5-a5ce93196c38' # str | Filter by category ID (a UUID from `GET /inbound/categories/`) or, when your account buys bundles, by one bundle: \"<category id>__<plan>\", as returned in `category_id`. (optional)
    country_id = '98c0e625-a96a-495e-a4eb-da26d5e75a2c' # str | Filter by country id (optional)

    try:
        # Get Packages
        api_response = api_instance.inbound_packages(page_number=page_number, page_size=page_size, destination_id=destination_id, category_id=category_id, country_id=country_id)
        print("The response of NumbersApi->inbound_packages:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_packages: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page_number** | **int**| Page number, starting at 1 | [optional] [default to 1]
 **page_size** | **int**| Items per page | [optional] [default to 10]
 **destination_id** | **str**| Filter by destination id | [optional] 
 **category_id** | **str**| Filter by category ID (a UUID from &#x60;GET /inbound/categories/&#x60;) or, when your account buys bundles, by one bundle: \&quot;&lt;category id&gt;__&lt;plan&gt;\&quot;, as returned in &#x60;category_id&#x60;. | [optional] 
 **country_id** | **str**| Filter by country id | [optional] 

### Return type

[**GetInboundPackages**](GetInboundPackages.md)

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

# **inbound_trunk_create**
> CreateInboundTrunkResponse inbound_trunk_create(create_inbound_trunk_request)

Create Inbound Trunk

Create an inbound trunk. Then point numbers at it with `PATCH /inbound/numbers/{number_id}/`
(`voice_forward_type`: `inbound_trunk`, `voice_forward_destination`: the `trunk_id`) or when ordering numbers.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.create_inbound_trunk_request import CreateInboundTrunkRequest
from parinfinity.models.create_inbound_trunk_response import CreateInboundTrunkResponse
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
    api_instance = parinfinity.NumbersApi(api_client)
    create_inbound_trunk_request = parinfinity.CreateInboundTrunkRequest() # CreateInboundTrunkRequest | 

    try:
        # Create Inbound Trunk
        api_response = api_instance.inbound_trunk_create(create_inbound_trunk_request)
        print("The response of NumbersApi->inbound_trunk_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_trunk_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_inbound_trunk_request** | [**CreateInboundTrunkRequest**](CreateInboundTrunkRequest.md)|  | 

### Return type

[**CreateInboundTrunkResponse**](CreateInboundTrunkResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  -  |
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

# **inbound_trunk_delete**
> DeleteInboundTrunkResponse inbound_trunk_delete(trunk_id)

Delete Inbound Trunk

Delete a trunk. Refused (`422`, with the numbers) while numbers forward to it: change their forwarding first.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.delete_inbound_trunk_response import DeleteInboundTrunkResponse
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
    api_instance = parinfinity.NumbersApi(api_client)
    trunk_id = 'trunk_id_example' # str | 

    try:
        # Delete Inbound Trunk
        api_response = api_instance.inbound_trunk_delete(trunk_id)
        print("The response of NumbersApi->inbound_trunk_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_trunk_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **trunk_id** | **str**|  | 

### Return type

[**DeleteInboundTrunkResponse**](DeleteInboundTrunkResponse.md)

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

# **inbound_trunk_get**
> GetInboundTrunkResponse inbound_trunk_get(trunk_id)

Get Inbound Trunk

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_trunk_response import GetInboundTrunkResponse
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
    api_instance = parinfinity.NumbersApi(api_client)
    trunk_id = 'trunk_id_example' # str | 

    try:
        # Get Inbound Trunk
        api_response = api_instance.inbound_trunk_get(trunk_id)
        print("The response of NumbersApi->inbound_trunk_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_trunk_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **trunk_id** | **str**|  | 

### Return type

[**GetInboundTrunkResponse**](GetInboundTrunkResponse.md)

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

# **inbound_trunk_update**
> UpdateInboundTrunkResponse inbound_trunk_update(trunk_id, update_inbound_trunk_request)

Update Inbound Trunk

Change a trunk. Send only the fields to change; the others are kept. Every number forwarding to the trunk is
re-routed straight away (`numbers_updated`).


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.update_inbound_trunk_request import UpdateInboundTrunkRequest
from parinfinity.models.update_inbound_trunk_response import UpdateInboundTrunkResponse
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
    api_instance = parinfinity.NumbersApi(api_client)
    trunk_id = 'trunk_id_example' # str | 
    update_inbound_trunk_request = parinfinity.UpdateInboundTrunkRequest() # UpdateInboundTrunkRequest | 

    try:
        # Update Inbound Trunk
        api_response = api_instance.inbound_trunk_update(trunk_id, update_inbound_trunk_request)
        print("The response of NumbersApi->inbound_trunk_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_trunk_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **trunk_id** | **str**|  | 
 **update_inbound_trunk_request** | [**UpdateInboundTrunkRequest**](UpdateInboundTrunkRequest.md)|  | 

### Return type

[**UpdateInboundTrunkResponse**](UpdateInboundTrunkResponse.md)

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
**422** | Unprocessable Entity |  -  |
**429** | Too Many Requests |  -  |
**500** | Internal Server Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **inbound_trunks_list**
> ListInboundTrunksResponse inbound_trunks_list()

List Inbound Trunks

Your inbound trunks: where we deliver calls to your numbers (your server's IPs, the transport and how the called
number is rewritten). A number uses one when its `voice_forward_type` is `inbound_trunk` (or `ip`) and its
`voice_forward_destination` is the `trunk_id`. The same trunks are on the portal under **Numbers → Inbound trunks**.
Enterprise and Wholesale accounts; needs the *numbers* scope.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.list_inbound_trunks_response import ListInboundTrunksResponse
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
    api_instance = parinfinity.NumbersApi(api_client)

    try:
        # List Inbound Trunks
        api_response = api_instance.inbound_trunks_list()
        print("The response of NumbersApi->inbound_trunks_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_trunks_list: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ListInboundTrunksResponse**](ListInboundTrunksResponse.md)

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

# **inbound_types**
> GetInboundTypes inbound_types()

Get Types

Returns Types available for Numbers.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.get_inbound_types import GetInboundTypes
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
    api_instance = parinfinity.NumbersApi(api_client)

    try:
        # Get Types
        api_response = api_instance.inbound_types()
        print("The response of NumbersApi->inbound_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->inbound_types: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**GetInboundTypes**](GetInboundTypes.md)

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

# **post_inbound_orders**
> PostInboundOrder post_inbound_orders(create_number_order_request)

Create Order

Create an Order


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import parinfinity
from parinfinity.models.create_number_order_request import CreateNumberOrderRequest
from parinfinity.models.post_inbound_order import PostInboundOrder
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
    api_instance = parinfinity.NumbersApi(api_client)
    create_number_order_request = {"package_id":"12345dabuasdni23ndas","category_id":"fc817204-79ee-4af1-b69c-1eccd8ec3935","quantity":1,"channels":1,"kyc_id":"2nbiu298das34","voice_forward_type":"extension","voice_forward_destination":"1234"} # CreateNumberOrderRequest | 

    try:
        # Create Order
        api_response = api_instance.post_inbound_orders(create_number_order_request)
        print("The response of NumbersApi->post_inbound_orders:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NumbersApi->post_inbound_orders: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_number_order_request** | [**CreateNumberOrderRequest**](CreateNumberOrderRequest.md)|  | 

### Return type

[**PostInboundOrder**](PostInboundOrder.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

