# UpdateInboundTrunkRequest

Send only the fields to change, at least one. A field that is left out keeps its value.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** | 2 to 40 letters, numbers, spaces, _ . or -; unique in your account. | [optional] 
**destinations** | **List[str]** | 1 to 5 IPv4 addresses, each as \&quot;ip\&quot; or \&quot;ip:port\&quot; (5060 when no port is given). Calls are shared equally. Also accepted: one comma separated text, or objects with &#x60;ip&#x60; and &#x60;port&#x60;. | [optional] 
**transport** | **str** |  | [optional] 
**strip** | **int** |  | [optional] 
**prefix** | **str** |  | [optional] 
**suffix** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.update_inbound_trunk_request import UpdateInboundTrunkRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateInboundTrunkRequest from a JSON string
update_inbound_trunk_request_instance = UpdateInboundTrunkRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateInboundTrunkRequest.to_json())

# convert the object into a dict
update_inbound_trunk_request_dict = update_inbound_trunk_request_instance.to_dict()
# create an instance of UpdateInboundTrunkRequest from a dict
update_inbound_trunk_request_from_dict = UpdateInboundTrunkRequest.from_dict(update_inbound_trunk_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


