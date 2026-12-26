# AIErrorResponseError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | [**AIErrorResponseErrorCode**](AIErrorResponseErrorCode.md) |  | 
**message** | **str** |  | 
**reason** | **str** | Only for errors of the API key, allowed IPs and rate limit. | [optional] 

## Example

```python
from parinfinity.models.ai_error_response_error import AIErrorResponseError

# TODO update the JSON string below
json = "{}"
# create an instance of AIErrorResponseError from a JSON string
ai_error_response_error_instance = AIErrorResponseError.from_json(json)
# print the JSON string representation of the object
print(AIErrorResponseError.to_json())

# convert the object into a dict
ai_error_response_error_dict = ai_error_response_error_instance.to_dict()
# create an instance of AIErrorResponseError from a dict
ai_error_response_error_from_dict = AIErrorResponseError.from_dict(ai_error_response_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


