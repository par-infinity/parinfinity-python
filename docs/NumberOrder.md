# NumberOrder


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**var_date** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**total_amount** | **float** |  | [optional] 
**packages** | [**List[NumberOrderPackage]**](NumberOrderPackage.md) |  | [optional] 

## Example

```python
from parinfinity.models.number_order import NumberOrder

# TODO update the JSON string below
json = "{}"
# create an instance of NumberOrder from a JSON string
number_order_instance = NumberOrder.from_json(json)
# print the JSON string representation of the object
print(NumberOrder.to_json())

# convert the object into a dict
number_order_dict = number_order_instance.to_dict()
# create an instance of NumberOrder from a dict
number_order_from_dict = NumberOrder.from_dict(number_order_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


