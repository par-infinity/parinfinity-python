# OpenAIErrorResponseError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**type** | **str** |  | 
**param** | **str** |  | [optional] 
**code** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.open_ai_error_response_error import OpenAIErrorResponseError

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAIErrorResponseError from a JSON string
open_ai_error_response_error_instance = OpenAIErrorResponseError.from_json(json)
# print the JSON string representation of the object
print(OpenAIErrorResponseError.to_json())

# convert the object into a dict
open_ai_error_response_error_dict = open_ai_error_response_error_instance.to_dict()
# create an instance of OpenAIErrorResponseError from a dict
open_ai_error_response_error_from_dict = OpenAIErrorResponseError.from_dict(open_ai_error_response_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


