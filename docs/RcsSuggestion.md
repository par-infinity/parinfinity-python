# RcsSuggestion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | - &#x60;reply&#x60;: sends its text back to you - &#x60;url&#x60;: needs &#x60;url&#x60; - &#x60;dial&#x60;: needs &#x60;phone_number&#x60; - &#x60;location&#x60;: needs &#x60;latitude&#x60; and &#x60;longitude&#x60;, or &#x60;query&#x60; - &#x60;share_location&#x60;: asks the user for a location - &#x60;calendar&#x60;: needs &#x60;title&#x60;, &#x60;start_time&#x60; and &#x60;end_time&#x60; - &#x60;copy&#x60;: needs &#x60;copy_text&#x60;  | 
**text** | **str** |  | 
**reply_id** | **str** | Your own value, sent back in &#x60;rcs_received&#x60; when the user taps it. Without it, &#x60;text&#x60; is sent back. | [optional] 
**persistent** | **bool** | Only for &#x60;text&#x60; messages, at most 4. The button stays with the message in Google Messages. | [optional] 
**url** | **str** |  | [optional] 
**webview** | **str** | Opens &#x60;url&#x60; inside the messages app, where the phone supports it | [optional] 
**phone_number** | **str** |  | [optional] 
**latitude** | **float** |  | [optional] 
**longitude** | **float** |  | [optional] 
**label** | **str** | Name shown at the location | [optional] 
**query** | **str** | Text to search on the map, instead of &#x60;latitude&#x60; and &#x60;longitude&#x60; | [optional] 
**title** | **str** | Calendar event title | [optional] 
**description** | **str** | Calendar event description, or the description of a webview for screen readers | [optional] 
**start_time** | **datetime** |  | [optional] 
**end_time** | **datetime** |  | [optional] 
**copy_text** | **str** |  | [optional] 
**fallback_url** | **str** | Opened when the phone does not support the action | [optional] 

## Example

```python
from parinfinity.models.rcs_suggestion import RcsSuggestion

# TODO update the JSON string below
json = "{}"
# create an instance of RcsSuggestion from a JSON string
rcs_suggestion_instance = RcsSuggestion.from_json(json)
# print the JSON string representation of the object
print(RcsSuggestion.to_json())

# convert the object into a dict
rcs_suggestion_dict = rcs_suggestion_instance.to_dict()
# create an instance of RcsSuggestion from a dict
rcs_suggestion_from_dict = RcsSuggestion.from_dict(rcs_suggestion_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


