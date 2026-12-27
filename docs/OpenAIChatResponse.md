# OpenAIChatResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Also the &#x60;request_id&#x60; for **Get an AI request**, which has the charge. | 
**object** | **str** |  | 
**created** | **int** |  | 
**model** | **str** |  | 
**choices** | [**List[OpenAIChatResponseChoicesInner]**](OpenAIChatResponseChoicesInner.md) |  | 
**usage** | [**OpenAIUsage**](OpenAIUsage.md) |  | [optional] 

## Example

```python
from parinfinity.models.open_ai_chat_response import OpenAIChatResponse

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAIChatResponse from a JSON string
open_ai_chat_response_instance = OpenAIChatResponse.from_json(json)
# print the JSON string representation of the object
print(OpenAIChatResponse.to_json())

# convert the object into a dict
open_ai_chat_response_dict = open_ai_chat_response_instance.to_dict()
# create an instance of OpenAIChatResponse from a dict
open_ai_chat_response_from_dict = OpenAIChatResponse.from_dict(open_ai_chat_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


