# InboundCountry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.inbound_country import InboundCountry

# TODO update the JSON string below
json = "{}"
# create an instance of InboundCountry from a JSON string
inbound_country_instance = InboundCountry.from_json(json)
# print the JSON string representation of the object
print(InboundCountry.to_json())

# convert the object into a dict
inbound_country_dict = inbound_country_instance.to_dict()
# create an instance of InboundCountry from a dict
inbound_country_from_dict = InboundCountry.from_dict(inbound_country_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


