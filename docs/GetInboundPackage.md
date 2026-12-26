# GetInboundPackage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**NumberPackage**](NumberPackage.md) |  | 

## Example

```python
from parinfinity.models.get_inbound_package import GetInboundPackage

# TODO update the JSON string below
json = "{}"
# create an instance of GetInboundPackage from a JSON string
get_inbound_package_instance = GetInboundPackage.from_json(json)
# print the JSON string representation of the object
print(GetInboundPackage.to_json())

# convert the object into a dict
get_inbound_package_dict = get_inbound_package_instance.to_dict()
# create an instance of GetInboundPackage from a dict
get_inbound_package_from_dict = GetInboundPackage.from_dict(get_inbound_package_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


