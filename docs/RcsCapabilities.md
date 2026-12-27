# RcsCapabilities


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**to** | **str** |  | [optional] 
**reachable** | **bool** |  | [optional] 
**features** | **List[str]** |  | [optional] 

## Example

```python
from parinfinity.models.rcs_capabilities import RcsCapabilities

# TODO update the JSON string below
json = "{}"
# create an instance of RcsCapabilities from a JSON string
rcs_capabilities_instance = RcsCapabilities.from_json(json)
# print the JSON string representation of the object
print(RcsCapabilities.to_json())

# convert the object into a dict
rcs_capabilities_dict = rcs_capabilities_instance.to_dict()
# create an instance of RcsCapabilities from a dict
rcs_capabilities_from_dict = RcsCapabilities.from_dict(rcs_capabilities_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


