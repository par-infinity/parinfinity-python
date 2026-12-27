# ChatContentPartImageUrl

For `image_url`, only in a `user` message and only with models that accept images. At most 10 images per request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | An https URL, or a png, jpeg, webp or gif as a data URL (&#x60;data:image/png;base64,...&#x60;). | 
**detail** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.chat_content_part_image_url import ChatContentPartImageUrl

# TODO update the JSON string below
json = "{}"
# create an instance of ChatContentPartImageUrl from a JSON string
chat_content_part_image_url_instance = ChatContentPartImageUrl.from_json(json)
# print the JSON string representation of the object
print(ChatContentPartImageUrl.to_json())

# convert the object into a dict
chat_content_part_image_url_dict = chat_content_part_image_url_instance.to_dict()
# create an instance of ChatContentPartImageUrl from a dict
chat_content_part_image_url_from_dict = ChatContentPartImageUrl.from_dict(chat_content_part_image_url_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


