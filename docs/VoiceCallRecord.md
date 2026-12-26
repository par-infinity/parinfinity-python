# VoiceCallRecord


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**detected_callerid** | **str** | Caller number. Present on normalized current and legacy records. | [optional] 
**caller** | **str** | Caller number on records that have not been normalized. | [optional] 
**in_callee** | **str** | Called number. Present on normalized current and legacy records. | [optional] 
**callee** | **str** | Called number on records that have not been normalized. | [optional] 
**src_ip** | **str** | IP address on your side of the call. Empty when not known. | [optional] 
**client_ip** | **str** | Same as &#x60;src_ip&#x60; (legacy voice accounts only). | [optional] 
**codec** | **str** |  | [optional] 
**client** | **str** |  | [optional] 
**client_account** | **str** |  | [optional] 
**country_code** | **str** |  | [optional] 
**area_code** | **str** |  | [optional] 
**areacode** | **str** | Legacy form of &#x60;area_code&#x60;. | [optional] 
**country** | **str** |  | [optional] 
**start_time** | **datetime** |  | [optional] 
**answer_time** | **datetime** |  | [optional] 
**end_time** | **datetime** |  | [optional] 
**call_duration** | **float** |  | [optional] 
**client_charged_duration** | **float** |  | [optional] 
**client_charges** | **float** |  | [optional] 
**extension** | **str** |  | [optional] 
**fail_reason** | [**VoiceCallRecordFailReason**](VoiceCallRecordFailReason.md) |  | [optional] 
**termination_reason** | [**VoiceCallRecordTerminationReason**](VoiceCallRecordTerminationReason.md) |  | [optional] 
**hangup_side** | **str** |  | [optional] 
**direction** | **str** |  | [optional] 
**call_direction** | **str** |  | [optional] 
**callee_type** | [**VoiceCallRecordCalleeType**](VoiceCallRecordCalleeType.md) |  | [optional] 
**call_id** | **str** | Switch call ID (current voice accounts). Use it with &#x60;GET /call/recording/{call_id}/&#x60; to download the call&#39;s recording.  | [optional] 
**recording** | **bool** | &#x60;true&#x60; if the call was recorded (an answered call on your PBX). Download it with &#x60;GET /call/recording/{call_id}/&#x60;; right after the call it may answer \&quot;Recording not ready yet\&quot; for a few seconds. Always &#x60;false&#x60; for legacy voice accounts.  | [optional] 

## Example

```python
from parinfinity.models.voice_call_record import VoiceCallRecord

# TODO update the JSON string below
json = "{}"
# create an instance of VoiceCallRecord from a JSON string
voice_call_record_instance = VoiceCallRecord.from_json(json)
# print the JSON string representation of the object
print(VoiceCallRecord.to_json())

# convert the object into a dict
voice_call_record_dict = voice_call_record_instance.to_dict()
# create an instance of VoiceCallRecord from a dict
voice_call_record_from_dict = VoiceCallRecord.from_dict(voice_call_record_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


