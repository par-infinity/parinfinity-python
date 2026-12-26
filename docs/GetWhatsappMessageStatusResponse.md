# GetWhatsappMessageStatusResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[WhatsappMessageStatus]**](WhatsappMessageStatus.md) |  | 

## Example

```python
from parinfinity.models.get_whatsapp_message_status_response import GetWhatsappMessageStatusResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetWhatsappMessageStatusResponse from a JSON string
get_whatsapp_message_status_response_instance = GetWhatsappMessageStatusResponse.from_json(json)
# print the JSON string representation of the object
print(GetWhatsappMessageStatusResponse.to_json())

# convert the object into a dict
get_whatsapp_message_status_response_dict = get_whatsapp_message_status_response_instance.to_dict()
# create an instance of GetWhatsappMessageStatusResponse from a dict
get_whatsapp_message_status_response_from_dict = GetWhatsappMessageStatusResponse.from_dict(get_whatsapp_message_status_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


