# InboundDestinationType


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**name** | **str** |  | 

## Example

```python
from parinfinity.models.inbound_destination_type import InboundDestinationType

# TODO update the JSON string below
json = "{}"
# create an instance of InboundDestinationType from a JSON string
inbound_destination_type_instance = InboundDestinationType.from_json(json)
# print the JSON string representation of the object
print(InboundDestinationType.to_json())

# convert the object into a dict
inbound_destination_type_dict = inbound_destination_type_instance.to_dict()
# create an instance of InboundDestinationType from a dict
inbound_destination_type_from_dict = InboundDestinationType.from_dict(inbound_destination_type_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


