# NumberPackage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**package_name** | **str** |  | [optional] 
**destination_id** | **str** |  | [optional] 
**currency** | **str** |  | [optional] 
**categories** | [**List[NumberPackageCategory]**](NumberPackageCategory.md) |  | [optional] 

## Example

```python
from parinfinity.models.number_package import NumberPackage

# TODO update the JSON string below
json = "{}"
# create an instance of NumberPackage from a JSON string
number_package_instance = NumberPackage.from_json(json)
# print the JSON string representation of the object
print(NumberPackage.to_json())

# convert the object into a dict
number_package_dict = number_package_instance.to_dict()
# create an instance of NumberPackage from a dict
number_package_from_dict = NumberPackage.from_dict(number_package_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


