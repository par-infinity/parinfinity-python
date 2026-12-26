# GetSMSReports


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[SmsRecord]**](SmsRecord.md) |  | 
**total_count** | **int** |  | 
**paging** | [**Paging**](Paging.md) |  | [optional] 

## Example

```python
from parinfinity.models.get_sms_reports import GetSMSReports

# TODO update the JSON string below
json = "{}"
# create an instance of GetSMSReports from a JSON string
get_sms_reports_instance = GetSMSReports.from_json(json)
# print the JSON string representation of the object
print(GetSMSReports.to_json())

# convert the object into a dict
get_sms_reports_dict = get_sms_reports_instance.to_dict()
# create an instance of GetSMSReports from a dict
get_sms_reports_from_dict = GetSMSReports.from_dict(get_sms_reports_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


