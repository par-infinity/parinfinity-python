# ListCallRecordingsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **str** |  | [optional] 
**total_count** | **int** |  | [optional] 
**data** | [**List[CallRecording]**](CallRecording.md) |  | [optional] 
**paging** | [**Paging**](Paging.md) |  | [optional] 

## Example

```python
from parinfinity.models.list_call_recordings_response import ListCallRecordingsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ListCallRecordingsResponse from a JSON string
list_call_recordings_response_instance = ListCallRecordingsResponse.from_json(json)
# print the JSON string representation of the object
print(ListCallRecordingsResponse.to_json())

# convert the object into a dict
list_call_recordings_response_dict = list_call_recordings_response_instance.to_dict()
# create an instance of ListCallRecordingsResponse from a dict
list_call_recordings_response_from_dict = ListCallRecordingsResponse.from_dict(list_call_recordings_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


