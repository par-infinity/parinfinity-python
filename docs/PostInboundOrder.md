# PostInboundOrder


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**order_id** | **str** |  | 
**status** | **str** |  | 
**total_amount** | **float** |  | 

## Example

```python
from parinfinity.models.post_inbound_order import PostInboundOrder

# TODO update the JSON string below
json = "{}"
# create an instance of PostInboundOrder from a JSON string
post_inbound_order_instance = PostInboundOrder.from_json(json)
# print the JSON string representation of the object
print(PostInboundOrder.to_json())

# convert the object into a dict
post_inbound_order_dict = post_inbound_order_instance.to_dict()
# create an instance of PostInboundOrder from a dict
post_inbound_order_from_dict = PostInboundOrder.from_dict(post_inbound_order_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


