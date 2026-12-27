# OpenAIChatRequest

The chat request of OpenAI. A field or value that is not supported is refused with `400`, never ignored.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | **str** | A model &#x60;id&#x60; of **List models (OpenAI format)**. | 
**messages** | [**List[ChatMessage]**](ChatMessage.md) |  | 
**max_tokens** | **int** | Most tokens the answer may have; &#x60;max_completion_tokens&#x60; is the same. The highest value is a limit of your account. | [optional] 
**max_completion_tokens** | **int** |  | [optional] 
**stream** | **bool** | &#x60;true&#x60;: the answer comes in parts, as server-sent events that end with &#x60;data: [DONE]&#x60;. | [optional] [default to False]
**stream_options** | [**OpenAIChatRequestStreamOptions**](OpenAIChatRequestStreamOptions.md) |  | [optional] 
**user** | **str** | Accepted, not used. | [optional] 
**temperature** | **float** |  | [optional] 
**top_p** | **float** |  | [optional] 
**seed** | **int** |  | [optional] 
**stop** | [**ChatExtraArgsStop**](ChatExtraArgsStop.md) |  | [optional] 
**tools** | **List[Dict[str, object]]** |  | [optional] 
**tool_choice** | [**ChatExtraArgsToolChoice**](ChatExtraArgsToolChoice.md) |  | [optional] 
**response_format** | **Dict[str, object]** |  | [optional] 
**frequency_penalty** | **float** |  | [optional] 
**presence_penalty** | **float** |  | [optional] 
**parallel_tool_calls** | **bool** |  | [optional] 

## Example

```python
from parinfinity.models.open_ai_chat_request import OpenAIChatRequest

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAIChatRequest from a JSON string
open_ai_chat_request_instance = OpenAIChatRequest.from_json(json)
# print the JSON string representation of the object
print(OpenAIChatRequest.to_json())

# convert the object into a dict
open_ai_chat_request_dict = open_ai_chat_request_instance.to_dict()
# create an instance of OpenAIChatRequest from a dict
open_ai_chat_request_from_dict = OpenAIChatRequest.from_dict(open_ai_chat_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


