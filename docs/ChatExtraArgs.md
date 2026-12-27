# ChatExtraArgs

Optional model settings. They can also be given next to `model`, without `extra_args`. No other names are accepted.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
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
from parinfinity.models.chat_extra_args import ChatExtraArgs

# TODO update the JSON string below
json = "{}"
# create an instance of ChatExtraArgs from a JSON string
chat_extra_args_instance = ChatExtraArgs.from_json(json)
# print the JSON string representation of the object
print(ChatExtraArgs.to_json())

# convert the object into a dict
chat_extra_args_dict = chat_extra_args_instance.to_dict()
# create an instance of ChatExtraArgs from a dict
chat_extra_args_from_dict = ChatExtraArgs.from_dict(chat_extra_args_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


