# ChatMessage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**role** | **str** |  | 
**content** | **object** | Text, or a list of parts (text and, for some models, images). May be null only for an &#x60;assistant&#x60; message with &#x60;tool_calls&#x60;. | [optional] 
**tool_calls** | **List[Dict[str, object]]** |  | [optional] 
**tool_call_id** | **str** | Required for the role &#x60;tool&#x60;. | [optional] 

## Example

```python
from parinfinity.models.chat_message import ChatMessage

# TODO update the JSON string below
json = "{}"
# create an instance of ChatMessage from a JSON string
chat_message_instance = ChatMessage.from_json(json)
# print the JSON string representation of the object
print(ChatMessage.to_json())

# convert the object into a dict
chat_message_dict = chat_message_instance.to_dict()
# create an instance of ChatMessage from a dict
chat_message_from_dict = ChatMessage.from_dict(chat_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


