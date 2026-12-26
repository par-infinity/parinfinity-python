# AIErrorResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | [**AIErrorResponseError**](AIErrorResponseError.md) |  | 

## Example

```python
from parinfinity.models.ai_error_response import AIErrorResponse

# TODO update the JSON string below
json = "{}"
# create an instance of AIErrorResponse from a JSON string
ai_error_response_instance = AIErrorResponse.from_json(json)
# print the JSON string representation of the object
print(AIErrorResponse.to_json())

# convert the object into a dict
ai_error_response_dict = ai_error_response_instance.to_dict()
# create an instance of AIErrorResponse from a dict
ai_error_response_from_dict = AIErrorResponse.from_dict(ai_error_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


