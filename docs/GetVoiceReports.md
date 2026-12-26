# GetVoiceReports


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[VoiceCallRecord]**](VoiceCallRecord.md) | Voice CDRs. Optional fields vary between current and legacy report backends. | 
**total_count** | **int** |  | 
**page_size** | **int** |  | 
**page_number** | **int** |  | 
**paging** | [**Paging**](Paging.md) |  | [optional] 

## Example

```python
from parinfinity.models.get_voice_reports import GetVoiceReports

# TODO update the JSON string below
json = "{}"
# create an instance of GetVoiceReports from a JSON string
get_voice_reports_instance = GetVoiceReports.from_json(json)
# print the JSON string representation of the object
print(GetVoiceReports.to_json())

# convert the object into a dict
get_voice_reports_dict = get_voice_reports_instance.to_dict()
# create an instance of GetVoiceReports from a dict
get_voice_reports_from_dict = GetVoiceReports.from_dict(get_voice_reports_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


