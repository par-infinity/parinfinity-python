# OpenAIErrorResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | [**OpenAIErrorResponseError**](OpenAIErrorResponseError.md) |  | 

## Example

```python
from parinfinity.models.open_ai_error_response import OpenAIErrorResponse

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAIErrorResponse from a JSON string
open_ai_error_response_instance = OpenAIErrorResponse.from_json(json)
# print the JSON string representation of the object
print(OpenAIErrorResponse.to_json())

# convert the object into a dict
open_ai_error_response_dict = open_ai_error_response_instance.to_dict()
# create an instance of OpenAIErrorResponse from a dict
open_ai_error_response_from_dict = OpenAIErrorResponse.from_dict(open_ai_error_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


