# OpenAIChatResponseChoicesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**index** | **int** |  | [optional] 
**finish_reason** | **str** |  | [optional] 
**message** | [**ChatMessage**](ChatMessage.md) |  | [optional] 

## Example

```python
from parinfinity.models.open_ai_chat_response_choices_inner import OpenAIChatResponseChoicesInner

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAIChatResponseChoicesInner from a JSON string
open_ai_chat_response_choices_inner_instance = OpenAIChatResponseChoicesInner.from_json(json)
# print the JSON string representation of the object
print(OpenAIChatResponseChoicesInner.to_json())

# convert the object into a dict
open_ai_chat_response_choices_inner_dict = open_ai_chat_response_choices_inner_instance.to_dict()
# create an instance of OpenAIChatResponseChoicesInner from a dict
open_ai_chat_response_choices_inner_from_dict = OpenAIChatResponseChoicesInner.from_dict(open_ai_chat_response_choices_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


