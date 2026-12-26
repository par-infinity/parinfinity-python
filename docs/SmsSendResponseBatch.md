# SmsSendResponseBatch


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 
**message** | **str** |  | [optional] 
**batch_id** | **str** | Identifies this batch in its delivery reports (sms_status events) | [optional] 

## Example

```python
from parinfinity.models.sms_send_response_batch import SmsSendResponseBatch

# TODO update the JSON string below
json = "{}"
# create an instance of SmsSendResponseBatch from a JSON string
sms_send_response_batch_instance = SmsSendResponseBatch.from_json(json)
# print the JSON string representation of the object
print(SmsSendResponseBatch.to_json())

# convert the object into a dict
sms_send_response_batch_dict = sms_send_response_batch_instance.to_dict()
# create an instance of SmsSendResponseBatch from a dict
sms_send_response_batch_from_dict = SmsSendResponseBatch.from_dict(sms_send_response_batch_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


