# GetInboundPackages


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[NumberPackage]**](NumberPackage.md) |  | 
**total_count** | **int** |  | 
**paging** | [**Paging**](Paging.md) |  | [optional] 

## Example

```python
from parinfinity.models.get_inbound_packages import GetInboundPackages

# TODO update the JSON string below
json = "{}"
# create an instance of GetInboundPackages from a JSON string
get_inbound_packages_instance = GetInboundPackages.from_json(json)
# print the JSON string representation of the object
print(GetInboundPackages.to_json())

# convert the object into a dict
get_inbound_packages_dict = get_inbound_packages_instance.to_dict()
# create an instance of GetInboundPackages from a dict
get_inbound_packages_from_dict = GetInboundPackages.from_dict(get_inbound_packages_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


