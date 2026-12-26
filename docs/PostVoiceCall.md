# PostVoiceCall


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | 
**message** | **str** |  | 
**originate_call_id** | **str** | ID of this call request. The same value is sent as &#x60;originate_call_id&#x60; in the call&#39;s &#x60;call_notification&#x60; webhooks, and it can be used to download the call&#39;s recording with &#x60;GET /call/recording/{call_id}&#x60;.  | 

## Example

```python
from parinfinity.models.post_voice_call import PostVoiceCall

# TODO update the JSON string below
json = "{}"
# create an instance of PostVoiceCall from a JSON string
post_voice_call_instance = PostVoiceCall.from_json(json)
# print the JSON string representation of the object
print(PostVoiceCall.to_json())

# convert the object into a dict
post_voice_call_dict = post_voice_call_instance.to_dict()
# create an instance of PostVoiceCall from a dict
post_voice_call_from_dict = PostVoiceCall.from_dict(post_voice_call_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


