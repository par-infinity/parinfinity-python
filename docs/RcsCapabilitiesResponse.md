# RcsCapabilitiesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**RcsCapabilities**](RcsCapabilities.md) |  | 

## Example

```python
from parinfinity.models.rcs_capabilities_response import RcsCapabilitiesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of RcsCapabilitiesResponse from a JSON string
rcs_capabilities_response_instance = RcsCapabilitiesResponse.from_json(json)
# print the JSON string representation of the object
print(RcsCapabilitiesResponse.to_json())

# convert the object into a dict
rcs_capabilities_response_dict = rcs_capabilities_response_instance.to_dict()
# create an instance of RcsCapabilitiesResponse from a dict
rcs_capabilities_response_from_dict = RcsCapabilitiesResponse.from_dict(rcs_capabilities_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


