# UpdateNumberResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 
**message** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.update_number_response import UpdateNumberResponse

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateNumberResponse from a JSON string
update_number_response_instance = UpdateNumberResponse.from_json(json)
# print the JSON string representation of the object
print(UpdateNumberResponse.to_json())

# convert the object into a dict
update_number_response_dict = update_number_response_instance.to_dict()
# create an instance of UpdateNumberResponse from a dict
update_number_response_from_dict = UpdateNumberResponse.from_dict(update_number_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


