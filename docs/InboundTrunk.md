# InboundTrunk


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**trunk_id** | **str** |  | [optional] 
**label** | **str** |  | [optional] 
**destinations** | [**List[InboundTrunkDestination]**](InboundTrunkDestination.md) |  | [optional] 
**transport** | **str** |  | [optional] 
**strip** | **int** | Leading digits removed from the called number (0-10). | [optional] 
**prefix** | **str** | Digits added before the called number (up to 10 of 0-9 + | [optional] 
**suffix** | **str** | Digits added after the called number. | [optional] 
**rewrite_applied** | **bool** | false while the transport / strip / prefix / suffix are saved but not yet applied by our switch (calls then go over UDP with the number unchanged). | [optional] 
**numbers** | **int** | Numbers forwarding to this trunk. | [optional] 
**created_at** | **datetime** |  | [optional] 
**updated_at** | **datetime** |  | [optional] 

## Example

```python
from parinfinity.models.inbound_trunk import InboundTrunk

# TODO update the JSON string below
json = "{}"
# create an instance of InboundTrunk from a JSON string
inbound_trunk_instance = InboundTrunk.from_json(json)
# print the JSON string representation of the object
print(InboundTrunk.to_json())

# convert the object into a dict
inbound_trunk_dict = inbound_trunk_instance.to_dict()
# create an instance of InboundTrunk from a dict
inbound_trunk_from_dict = InboundTrunk.from_dict(inbound_trunk_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


