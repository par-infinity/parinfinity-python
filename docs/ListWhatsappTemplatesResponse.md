# ListWhatsappTemplatesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[WhatsappTemplate]**](WhatsappTemplate.md) |  | 

## Example

```python
from parinfinity.models.list_whatsapp_templates_response import ListWhatsappTemplatesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ListWhatsappTemplatesResponse from a JSON string
list_whatsapp_templates_response_instance = ListWhatsappTemplatesResponse.from_json(json)
# print the JSON string representation of the object
print(ListWhatsappTemplatesResponse.to_json())

# convert the object into a dict
list_whatsapp_templates_response_dict = list_whatsapp_templates_response_instance.to_dict()
# create an instance of ListWhatsappTemplatesResponse from a dict
list_whatsapp_templates_response_from_dict = ListWhatsappTemplatesResponse.from_dict(list_whatsapp_templates_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


