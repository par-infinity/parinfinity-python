# SmsStatusItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message_id** | **str** |  | [optional] 
**status** | **str** | &#x60;ESME_ROK&#x60; once the operator accepted the message; after the delivery receipt, the final result: &#x60;DELIVRD&#x60;, &#x60;UNDELIV&#x60;, &#x60;REJECTD&#x60;, &#x60;EXPIRED&#x60;, &#x60;DELETED&#x60; or &#x60;UNKNOWN&#x60; (also in &#x60;delivery_report.status&#x60;). Other &#x60;ESME_…&#x60; values: refused when submitted.  | [optional] 
**var_from** | **str** |  | [optional] 
**to** | **str** |  | [optional] 
**country** | **str** |  | [optional] 
**country_code** | **str** |  | [optional] 
**message_count** | **str** |  | [optional] 
**direction** | **str** |  | [optional] 
**sent_at** | **datetime** |  | [optional] 
**delivery_report** | [**SmsStatusItemDeliveryReport**](SmsStatusItemDeliveryReport.md) |  | [optional] 

## Example

```python
from parinfinity.models.sms_status_item import SmsStatusItem

# TODO update the JSON string below
json = "{}"
# create an instance of SmsStatusItem from a JSON string
sms_status_item_instance = SmsStatusItem.from_json(json)
# print the JSON string representation of the object
print(SmsStatusItem.to_json())

# convert the object into a dict
sms_status_item_dict = sms_status_item_instance.to_dict()
# create an instance of SmsStatusItem from a dict
sms_status_item_from_dict = SmsStatusItem.from_dict(sms_status_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


