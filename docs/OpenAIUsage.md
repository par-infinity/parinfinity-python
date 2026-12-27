# OpenAIUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prompt_tokens** | **int** |  | [optional] 
**completion_tokens** | **int** |  | [optional] 
**total_tokens** | **int** |  | [optional] 
**prompt_tokens_details** | [**OpenAIUsagePromptTokensDetails**](OpenAIUsagePromptTokensDetails.md) |  | [optional] 
**completion_tokens_details** | [**OpenAIUsageCompletionTokensDetails**](OpenAIUsageCompletionTokensDetails.md) |  | [optional] 

## Example

```python
from parinfinity.models.open_ai_usage import OpenAIUsage

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAIUsage from a JSON string
open_ai_usage_instance = OpenAIUsage.from_json(json)
# print the JSON string representation of the object
print(OpenAIUsage.to_json())

# convert the object into a dict
open_ai_usage_dict = open_ai_usage_instance.to_dict()
# create an instance of OpenAIUsage from a dict
open_ai_usage_from_dict = OpenAIUsage.from_dict(open_ai_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


