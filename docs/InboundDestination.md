# InboundDestination


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**country_id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**destination_type** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.inbound_destination import InboundDestination

# TODO update the JSON string below
json = "{}"
# create an instance of InboundDestination from a JSON string
inbound_destination_instance = InboundDestination.from_json(json)
# print the JSON string representation of the object
print(InboundDestination.to_json())

# convert the object into a dict
inbound_destination_dict = inbound_destination_instance.to_dict()
# create an instance of InboundDestination from a dict
inbound_destination_from_dict = InboundDestination.from_dict(inbound_destination_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


