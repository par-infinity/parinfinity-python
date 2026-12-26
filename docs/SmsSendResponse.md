# SmsSendResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 
**message** | **str** |  | [optional] 
**origination_message_id** | [**SmsSendResponseOriginationMessageId**](SmsSendResponseOriginationMessageId.md) |  | [optional] 
**otp** | **str** | Only when the message had &#x60;#OTP4#&#x60; or &#x60;#OTP6#&#x60;: the code that was sent. | [optional] 

## Example

```python
from parinfinity.models.sms_send_response import SmsSendResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SmsSendResponse from a JSON string
sms_send_response_instance = SmsSendResponse.from_json(json)
# print the JSON string representation of the object
print(SmsSendResponse.to_json())

# convert the object into a dict
sms_send_response_dict = sms_send_response_instance.to_dict()
# create an instance of SmsSendResponse from a dict
sms_send_response_from_dict = SmsSendResponse.from_dict(sms_send_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


