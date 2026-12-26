# SmsSendResponseOriginationMessageId

The message ID. For a message longer than 159 characters, a list with one ID per joined SMS.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from parinfinity.models.sms_send_response_origination_message_id import SmsSendResponseOriginationMessageId

# TODO update the JSON string below
json = "{}"
# create an instance of SmsSendResponseOriginationMessageId from a JSON string
sms_send_response_origination_message_id_instance = SmsSendResponseOriginationMessageId.from_json(json)
# print the JSON string representation of the object
print(SmsSendResponseOriginationMessageId.to_json())

# convert the object into a dict
sms_send_response_origination_message_id_dict = sms_send_response_origination_message_id_instance.to_dict()
# create an instance of SmsSendResponseOriginationMessageId from a dict
sms_send_response_origination_message_id_from_dict = SmsSendResponseOriginationMessageId.from_dict(sms_send_response_origination_message_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


