# UpdateNumberRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**voice_forward_type** | **str** |  | 
**voice_forward_destination** | **str** |  | 

## Example

```python
from parinfinity.models.update_number_request import UpdateNumberRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateNumberRequest from a JSON string
update_number_request_instance = UpdateNumberRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateNumberRequest.to_json())

# convert the object into a dict
update_number_request_dict = update_number_request_instance.to_dict()
# create an instance of UpdateNumberRequest from a dict
update_number_request_from_dict = UpdateNumberRequest.from_dict(update_number_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


