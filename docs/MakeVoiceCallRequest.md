# MakeVoiceCallRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**to** | **str** |  | 
**var_from** | **str** |  | 
**number** | **str** |  | 
**from_type** | **str** |  | 

## Example

```python
from parinfinity.models.make_voice_call_request import MakeVoiceCallRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MakeVoiceCallRequest from a JSON string
make_voice_call_request_instance = MakeVoiceCallRequest.from_json(json)
# print the JSON string representation of the object
print(MakeVoiceCallRequest.to_json())

# convert the object into a dict
make_voice_call_request_dict = make_voice_call_request_instance.to_dict()
# create an instance of MakeVoiceCallRequest from a dict
make_voice_call_request_from_dict = MakeVoiceCallRequest.from_dict(make_voice_call_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


