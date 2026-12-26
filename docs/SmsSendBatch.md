# SmsSendBatch


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** | Approved sender ID or number. Leave it out to use the sender ID saved in the portal for the country of each number. | [optional] 
**sender_by_country** | **bool** | Optional. true: use the sender ID saved in the portal for the country of each number, and &#x60;from&#x60; for the other countries. | [optional] 
**phone_numbers** | **List[str]** |  | 
**message** | **str** |  | 
**bind_name** | **str** |  | 
**campaign_name** | **str** |  | 
**pe_id** | **str** | Optional. Send pe_id and template_id together. | [optional] 
**template_id** | **str** | Optional. Send pe_id and template_id together. | [optional] 

## Example

```python
from parinfinity.models.sms_send_batch import SmsSendBatch

# TODO update the JSON string below
json = "{}"
# create an instance of SmsSendBatch from a JSON string
sms_send_batch_instance = SmsSendBatch.from_json(json)
# print the JSON string representation of the object
print(SmsSendBatch.to_json())

# convert the object into a dict
sms_send_batch_dict = sms_send_batch_instance.to_dict()
# create an instance of SmsSendBatch from a dict
sms_send_batch_from_dict = SmsSendBatch.from_dict(sms_send_batch_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


