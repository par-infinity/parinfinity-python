# WhatsappMessageStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message_id** | **str** | &#x60;id&#x60; from **Send a WhatsApp message**. | [optional] 
**from_number** | **str** |  | [optional] 
**destination_number** | **str** |  | [optional] 
**message_direction** | **str** |  | [optional] 
**wa_id** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**sent_time** | **str** | UTC | [optional] 

## Example

```python
from parinfinity.models.whatsapp_message_status import WhatsappMessageStatus

# TODO update the JSON string below
json = "{}"
# create an instance of WhatsappMessageStatus from a JSON string
whatsapp_message_status_instance = WhatsappMessageStatus.from_json(json)
# print the JSON string representation of the object
print(WhatsappMessageStatus.to_json())

# convert the object into a dict
whatsapp_message_status_dict = whatsapp_message_status_instance.to_dict()
# create an instance of WhatsappMessageStatus from a dict
whatsapp_message_status_from_dict = WhatsappMessageStatus.from_dict(whatsapp_message_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


