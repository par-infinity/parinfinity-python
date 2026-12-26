# GetInboundCountryResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**InboundCountry**](InboundCountry.md) |  | 

## Example

```python
from parinfinity.models.get_inbound_country_response import GetInboundCountryResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetInboundCountryResponse from a JSON string
get_inbound_country_response_instance = GetInboundCountryResponse.from_json(json)
# print the JSON string representation of the object
print(GetInboundCountryResponse.to_json())

# convert the object into a dict
get_inbound_country_response_dict = get_inbound_country_response_instance.to_dict()
# create an instance of GetInboundCountryResponse from a dict
get_inbound_country_response_from_dict = GetInboundCountryResponse.from_dict(get_inbound_country_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


