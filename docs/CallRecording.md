# CallRecording


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**call_id** | **str** |  | [optional] 
**originate_call_id** | **str** |  | [optional] 
**switch_call_id** | **str** |  | [optional] 
**start_time** | **datetime** |  | [optional] 
**end_time** | **datetime** |  | [optional] 
**duration** | **float** |  | [optional] 
**caller** | **str** |  | [optional] 
**callee** | **str** |  | [optional] 
**extension** | **str** |  | [optional] 
**direction** | **str** |  | [optional] 
**recording_path** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.call_recording import CallRecording

# TODO update the JSON string below
json = "{}"
# create an instance of CallRecording from a JSON string
call_recording_instance = CallRecording.from_json(json)
# print the JSON string representation of the object
print(CallRecording.to_json())

# convert the object into a dict
call_recording_dict = call_recording_instance.to_dict()
# create an instance of CallRecording from a dict
call_recording_from_dict = CallRecording.from_dict(call_recording_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


