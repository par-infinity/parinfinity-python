# GetInboundTrunkResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**InboundTrunk**](InboundTrunk.md) |  | [optional] 

## Example

```python
from parinfinity.models.get_inbound_trunk_response import GetInboundTrunkResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetInboundTrunkResponse from a JSON string
get_inbound_trunk_response_instance = GetInboundTrunkResponse.from_json(json)
# print the JSON string representation of the object
print(GetInboundTrunkResponse.to_json())

# convert the object into a dict
get_inbound_trunk_response_dict = get_inbound_trunk_response_instance.to_dict()
# create an instance of GetInboundTrunkResponse from a dict
get_inbound_trunk_response_from_dict = GetInboundTrunkResponse.from_dict(get_inbound_trunk_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


