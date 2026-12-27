# ChatContentPart


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**text** | **str** | For &#x60;text&#x60;. | [optional] 
**image_url** | [**ChatContentPartImageUrl**](ChatContentPartImageUrl.md) |  | [optional] 

## Example

```python
from parinfinity.models.chat_content_part import ChatContentPart

# TODO update the JSON string below
json = "{}"
# create an instance of ChatContentPart from a JSON string
chat_content_part_instance = ChatContentPart.from_json(json)
# print the JSON string representation of the object
print(ChatContentPart.to_json())

# convert the object into a dict
chat_content_part_dict = chat_content_part_instance.to_dict()
# create an instance of ChatContentPart from a dict
chat_content_part_from_dict = ChatContentPart.from_dict(chat_content_part_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


