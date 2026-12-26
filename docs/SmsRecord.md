# SmsRecord


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**country_code** | **str** |  | 
**country** | **str** |  | 
**destination** | **str** |  | 
**message_count** | **str** |  | 
**message** | **str** |  | 
**status** | **str** |  | 
**direction** | **str** |  | 
**source** | **str** |  | 
**timestamp** | **str** |  | 

## Example

```python
from parinfinity.models.sms_record import SmsRecord

# TODO update the JSON string below
json = "{}"
# create an instance of SmsRecord from a JSON string
sms_record_instance = SmsRecord.from_json(json)
# print the JSON string representation of the object
print(SmsRecord.to_json())

# convert the object into a dict
sms_record_dict = sms_record_instance.to_dict()
# create an instance of SmsRecord from a dict
sms_record_from_dict = SmsRecord.from_dict(sms_record_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


