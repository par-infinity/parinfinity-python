# ReleaseNumberResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 
**message** | **str** |  | [optional] 
**number** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.release_number_response import ReleaseNumberResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ReleaseNumberResponse from a JSON string
release_number_response_instance = ReleaseNumberResponse.from_json(json)
# print the JSON string representation of the object
print(ReleaseNumberResponse.to_json())

# convert the object into a dict
release_number_response_dict = release_number_response_instance.to_dict()
# create an instance of ReleaseNumberResponse from a dict
release_number_response_from_dict = ReleaseNumberResponse.from_dict(release_number_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


