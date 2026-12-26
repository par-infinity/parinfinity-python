# SmsStatusItemDeliveryReport


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 
**error** | **str** |  | [optional] 
**done_date** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.sms_status_item_delivery_report import SmsStatusItemDeliveryReport

# TODO update the JSON string below
json = "{}"
# create an instance of SmsStatusItemDeliveryReport from a JSON string
sms_status_item_delivery_report_instance = SmsStatusItemDeliveryReport.from_json(json)
# print the JSON string representation of the object
print(SmsStatusItemDeliveryReport.to_json())

# convert the object into a dict
sms_status_item_delivery_report_dict = sms_status_item_delivery_report_instance.to_dict()
# create an instance of SmsStatusItemDeliveryReport from a dict
sms_status_item_delivery_report_from_dict = SmsStatusItemDeliveryReport.from_dict(sms_status_item_delivery_report_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


