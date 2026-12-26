# GetInboundOrders


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[NumberOrder]**](NumberOrder.md) |  | 
**total_count** | **int** |  | 
**paging** | [**Paging**](Paging.md) |  | [optional] 

## Example

```python
from parinfinity.models.get_inbound_orders import GetInboundOrders

# TODO update the JSON string below
json = "{}"
# create an instance of GetInboundOrders from a JSON string
get_inbound_orders_instance = GetInboundOrders.from_json(json)
# print the JSON string representation of the object
print(GetInboundOrders.to_json())

# convert the object into a dict
get_inbound_orders_dict = get_inbound_orders_instance.to_dict()
# create an instance of GetInboundOrders from a dict
get_inbound_orders_from_dict = GetInboundOrders.from_dict(get_inbound_orders_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


