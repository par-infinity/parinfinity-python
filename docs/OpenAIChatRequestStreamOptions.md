# OpenAIChatRequestStreamOptions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**include_usage** | **bool** | One more event with &#x60;usage&#x60; before the end. | [optional] 

## Example

```python
from parinfinity.models.open_ai_chat_request_stream_options import OpenAIChatRequestStreamOptions

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAIChatRequestStreamOptions from a JSON string
open_ai_chat_request_stream_options_instance = OpenAIChatRequestStreamOptions.from_json(json)
# print the JSON string representation of the object
print(OpenAIChatRequestStreamOptions.to_json())

# convert the object into a dict
open_ai_chat_request_stream_options_dict = open_ai_chat_request_stream_options_instance.to_dict()
# create an instance of OpenAIChatRequestStreamOptions from a dict
open_ai_chat_request_stream_options_from_dict = OpenAIChatRequestStreamOptions.from_dict(open_ai_chat_request_stream_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


