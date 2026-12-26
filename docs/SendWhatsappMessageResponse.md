# SendWhatsappMessageResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | 
**wa_id** | **str** | WhatsApp message ID; &#x60;-&#x60; when &#x60;status&#x60; is &#x60;failed&#x60;. | 
**id** | **str** | Our message ID. | 

## Example

```python
from parinfinity.models.send_whatsapp_message_response import SendWhatsappMessageResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SendWhatsappMessageResponse from a JSON string
send_whatsapp_message_response_instance = SendWhatsappMessageResponse.from_json(json)
# print the JSON string representation of the object
print(SendWhatsappMessageResponse.to_json())

# convert the object into a dict
send_whatsapp_message_response_dict = send_whatsapp_message_response_instance.to_dict()
# create an instance of SendWhatsappMessageResponse from a dict
send_whatsapp_message_response_from_dict = SendWhatsappMessageResponse.from_dict(send_whatsapp_message_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


