# SmsSend


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** | Approved sender ID or number. Leave it out to use the sender ID saved in the portal for the country of the number. | [optional] 
**to** | **str** |  | 
**message** | **str** | Use #OTP4# and #OTP6# as placeholder to generate OTP | 
**bind_name** | **str** |  | 
**pe_id** | **str** | Optional. Send pe_id and template_id together. | [optional] 
**template_id** | **str** | Optional. Send pe_id and template_id together. | [optional] 

## Example

```python
from parinfinity.models.sms_send import SmsSend

# TODO update the JSON string below
json = "{}"
# create an instance of SmsSend from a JSON string
sms_send_instance = SmsSend.from_json(json)
# print the JSON string representation of the object
print(SmsSend.to_json())

# convert the object into a dict
sms_send_dict = sms_send_instance.to_dict()
# create an instance of SmsSend from a dict
sms_send_from_dict = SmsSend.from_dict(sms_send_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


