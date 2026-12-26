# CreateInboundTrunkResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 
**message** | **str** |  | [optional] 
**data** | [**InboundTrunk**](InboundTrunk.md) |  | [optional] 

## Example

```python
from parinfinity.models.create_inbound_trunk_response import CreateInboundTrunkResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CreateInboundTrunkResponse from a JSON string
create_inbound_trunk_response_instance = CreateInboundTrunkResponse.from_json(json)
# print the JSON string representation of the object
print(CreateInboundTrunkResponse.to_json())

# convert the object into a dict
create_inbound_trunk_response_dict = create_inbound_trunk_response_instance.to_dict()
# create an instance of CreateInboundTrunkResponse from a dict
create_inbound_trunk_response_from_dict = CreateInboundTrunkResponse.from_dict(create_inbound_trunk_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


