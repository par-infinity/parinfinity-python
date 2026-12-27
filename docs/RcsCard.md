# RcsCard

Needs at least a title, a description or a file

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**media_id** | **str** | A file of your Media Center (instead of &#x60;link&#x60;) | [optional] 
**link** | **str** | Public link of an image, GIF, video or PDF | [optional] 
**thumbnail** | **str** |  | [optional] 
**alt_text** | **str** | Describes the image or video for screen readers | [optional] 
**height** | **str** |  | [optional] [default to 'medium']
**orientation** | **str** | Only for &#x60;card&#x60; | [optional] [default to 'vertical']
**image_side** | **str** | Only for a horizontal card | [optional] [default to 'left']
**suggestions** | [**List[RcsSuggestion]**](RcsSuggestion.md) |  | [optional] 

## Example

```python
from parinfinity.models.rcs_card import RcsCard

# TODO update the JSON string below
json = "{}"
# create an instance of RcsCard from a JSON string
rcs_card_instance = RcsCard.from_json(json)
# print the JSON string representation of the object
print(RcsCard.to_json())

# convert the object into a dict
rcs_card_dict = rcs_card_instance.to_dict()
# create an instance of RcsCard from a dict
rcs_card_from_dict = RcsCard.from_dict(rcs_card_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


