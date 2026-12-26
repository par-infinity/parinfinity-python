# UpdateInboundTrunkResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 
**message** | **str** |  | [optional] 
**numbers_updated** | **int** |  | [optional] 
**data** | [**InboundTrunk**](InboundTrunk.md) |  | [optional] 

## Example

```python
from parinfinity.models.update_inbound_trunk_response import UpdateInboundTrunkResponse

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateInboundTrunkResponse from a JSON string
update_inbound_trunk_response_instance = UpdateInboundTrunkResponse.from_json(json)
# print the JSON string representation of the object
print(UpdateInboundTrunkResponse.to_json())

# convert the object into a dict
update_inbound_trunk_response_dict = update_inbound_trunk_response_instance.to_dict()
# create an instance of UpdateInboundTrunkResponse from a dict
update_inbound_trunk_response_from_dict = UpdateInboundTrunkResponse.from_dict(update_inbound_trunk_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


