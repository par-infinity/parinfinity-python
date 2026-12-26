# InboundTrunkDestination


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ip** | **str** |  | [optional] 
**port** | **int** |  | [optional] 

## Example

```python
from parinfinity.models.inbound_trunk_destination import InboundTrunkDestination

# TODO update the JSON string below
json = "{}"
# create an instance of InboundTrunkDestination from a JSON string
inbound_trunk_destination_instance = InboundTrunkDestination.from_json(json)
# print the JSON string representation of the object
print(InboundTrunkDestination.to_json())

# convert the object into a dict
inbound_trunk_destination_dict = inbound_trunk_destination_instance.to_dict()
# create an instance of InboundTrunkDestination from a dict
inbound_trunk_destination_from_dict = InboundTrunkDestination.from_dict(inbound_trunk_destination_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


