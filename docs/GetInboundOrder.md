# GetInboundOrder


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**NumberOrder**](NumberOrder.md) |  | 

## Example

```python
from parinfinity.models.get_inbound_order import GetInboundOrder

# TODO update the JSON string below
json = "{}"
# create an instance of GetInboundOrder from a JSON string
get_inbound_order_instance = GetInboundOrder.from_json(json)
# print the JSON string representation of the object
print(GetInboundOrder.to_json())

# convert the object into a dict
get_inbound_order_dict = get_inbound_order_instance.to_dict()
# create an instance of GetInboundOrder from a dict
get_inbound_order_from_dict = GetInboundOrder.from_dict(get_inbound_order_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


