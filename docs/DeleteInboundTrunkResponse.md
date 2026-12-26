# DeleteInboundTrunkResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 
**message** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.delete_inbound_trunk_response import DeleteInboundTrunkResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteInboundTrunkResponse from a JSON string
delete_inbound_trunk_response_instance = DeleteInboundTrunkResponse.from_json(json)
# print the JSON string representation of the object
print(DeleteInboundTrunkResponse.to_json())

# convert the object into a dict
delete_inbound_trunk_response_dict = delete_inbound_trunk_response_instance.to_dict()
# create an instance of DeleteInboundTrunkResponse from a dict
delete_inbound_trunk_response_from_dict = DeleteInboundTrunkResponse.from_dict(delete_inbound_trunk_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


