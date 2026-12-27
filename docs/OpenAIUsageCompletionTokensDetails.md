# OpenAIUsageCompletionTokensDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reasoning_tokens** | **int** |  | [optional] 

## Example

```python
from parinfinity.models.open_ai_usage_completion_tokens_details import OpenAIUsageCompletionTokensDetails

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAIUsageCompletionTokensDetails from a JSON string
open_ai_usage_completion_tokens_details_instance = OpenAIUsageCompletionTokensDetails.from_json(json)
# print the JSON string representation of the object
print(OpenAIUsageCompletionTokensDetails.to_json())

# convert the object into a dict
open_ai_usage_completion_tokens_details_dict = open_ai_usage_completion_tokens_details_instance.to_dict()
# create an instance of OpenAIUsageCompletionTokensDetails from a dict
open_ai_usage_completion_tokens_details_from_dict = OpenAIUsageCompletionTokensDetails.from_dict(open_ai_usage_completion_tokens_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


