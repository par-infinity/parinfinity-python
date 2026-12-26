# GetInboundTypes


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[InboundDestinationType]**](InboundDestinationType.md) |  | 
**total_count** | **int** |  | 

## Example

```python
from parinfinity.models.get_inbound_types import GetInboundTypes

# TODO update the JSON string below
json = "{}"
# create an instance of GetInboundTypes from a JSON string
get_inbound_types_instance = GetInboundTypes.from_json(json)
# print the JSON string representation of the object
print(GetInboundTypes.to_json())

# convert the object into a dict
get_inbound_types_dict = get_inbound_types_instance.to_dict()
# create an instance of GetInboundTypes from a dict
get_inbound_types_from_dict = GetInboundTypes.from_dict(get_inbound_types_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


