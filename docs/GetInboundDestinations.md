# GetInboundDestinations


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[InboundDestination]**](InboundDestination.md) |  | 
**total_count** | **int** |  | 
**paging** | [**Paging**](Paging.md) |  | [optional] 

## Example

```python
from parinfinity.models.get_inbound_destinations import GetInboundDestinations

# TODO update the JSON string below
json = "{}"
# create an instance of GetInboundDestinations from a JSON string
get_inbound_destinations_instance = GetInboundDestinations.from_json(json)
# print the JSON string representation of the object
print(GetInboundDestinations.to_json())

# convert the object into a dict
get_inbound_destinations_dict = get_inbound_destinations_instance.to_dict()
# create an instance of GetInboundDestinations from a dict
get_inbound_destinations_from_dict = GetInboundDestinations.from_dict(get_inbound_destinations_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


