# OpenAIUsagePromptTokensDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cached_tokens** | **int** |  | [optional] 

## Example

```python
from parinfinity.models.open_ai_usage_prompt_tokens_details import OpenAIUsagePromptTokensDetails

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAIUsagePromptTokensDetails from a JSON string
open_ai_usage_prompt_tokens_details_instance = OpenAIUsagePromptTokensDetails.from_json(json)
# print the JSON string representation of the object
print(OpenAIUsagePromptTokensDetails.to_json())

# convert the object into a dict
open_ai_usage_prompt_tokens_details_dict = open_ai_usage_prompt_tokens_details_instance.to_dict()
# create an instance of OpenAIUsagePromptTokensDetails from a dict
open_ai_usage_prompt_tokens_details_from_dict = OpenAIUsagePromptTokensDetails.from_dict(open_ai_usage_prompt_tokens_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


