# ChatCompletionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**model** | **str** | A model enabled for your account. | 
**messages** | [**List[ChatMessage]**](ChatMessage.md) | The conversation so far, oldest first. | 
**max_output_tokens** | **int** | Most tokens the answer may have. The highest value is a limit of your account. | [optional] 
**stream** | **bool** | &#x60;true&#x60;: the answer comes in parts, as server-sent events. | [optional] [default to False]
**extra_args** | [**ChatExtraArgs**](ChatExtraArgs.md) |  | [optional] 

## Example

```python
from parinfinity.models.chat_completion_request import ChatCompletionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ChatCompletionRequest from a JSON string
chat_completion_request_instance = ChatCompletionRequest.from_json(json)
# print the JSON string representation of the object
print(ChatCompletionRequest.to_json())

# convert the object into a dict
chat_completion_request_dict = chat_completion_request_instance.to_dict()
# create an instance of ChatCompletionRequest from a dict
chat_completion_request_from_dict = ChatCompletionRequest.from_dict(chat_completion_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


