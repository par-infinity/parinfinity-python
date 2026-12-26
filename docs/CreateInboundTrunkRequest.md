# CreateInboundTrunkRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** | 2 to 40 letters, numbers, spaces, _ . or -; unique in your account. | 
**destinations** | **List[str]** | 1 to 5 IPv4 addresses, each as \&quot;ip\&quot; or \&quot;ip:port\&quot; (5060 when no port is given). Calls are shared equally. Also accepted: one comma separated text, or objects with &#x60;ip&#x60; and &#x60;port&#x60;. | 
**transport** | **str** |  | [optional] [default to 'udp']
**strip** | **int** |  | [optional] [default to 0]
**prefix** | **str** |  | [optional] [default to '']
**suffix** | **str** |  | [optional] [default to '']

## Example

```python
from parinfinity.models.create_inbound_trunk_request import CreateInboundTrunkRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateInboundTrunkRequest from a JSON string
create_inbound_trunk_request_instance = CreateInboundTrunkRequest.from_json(json)
# print the JSON string representation of the object
print(CreateInboundTrunkRequest.to_json())

# convert the object into a dict
create_inbound_trunk_request_dict = create_inbound_trunk_request_instance.to_dict()
# create an instance of CreateInboundTrunkRequest from a dict
create_inbound_trunk_request_from_dict = CreateInboundTrunkRequest.from_dict(create_inbound_trunk_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


