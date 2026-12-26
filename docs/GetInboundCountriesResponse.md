# GetInboundCountriesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[InboundCountry]**](InboundCountry.md) |  | 
**total_count** | **int** |  | 

## Example

```python
from parinfinity.models.get_inbound_countries_response import GetInboundCountriesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetInboundCountriesResponse from a JSON string
get_inbound_countries_response_instance = GetInboundCountriesResponse.from_json(json)
# print the JSON string representation of the object
print(GetInboundCountriesResponse.to_json())

# convert the object into a dict
get_inbound_countries_response_dict = get_inbound_countries_response_instance.to_dict()
# create an instance of GetInboundCountriesResponse from a dict
get_inbound_countries_response_from_dict = GetInboundCountriesResponse.from_dict(get_inbound_countries_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


