# NumberOrderPackage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pack** | [**OrderedPack**](OrderedPack.md) |  | 
**category** | **str** |  | 
**channels** | **float** |  | 
**quantity** | **float** |  | 
**numbers** | **List[str]** |  | 

## Example

```python
from parinfinity.models.number_order_package import NumberOrderPackage

# TODO update the JSON string below
json = "{}"
# create an instance of NumberOrderPackage from a JSON string
number_order_package_instance = NumberOrderPackage.from_json(json)
# print the JSON string representation of the object
print(NumberOrderPackage.to_json())

# convert the object into a dict
number_order_package_dict = number_order_package_instance.to_dict()
# create an instance of NumberOrderPackage from a dict
number_order_package_from_dict = NumberOrderPackage.from_dict(number_order_package_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


