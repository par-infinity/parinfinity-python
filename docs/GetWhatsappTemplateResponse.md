# GetWhatsappTemplateResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[WhatsappTemplateDetails]**](WhatsappTemplateDetails.md) |  | 

## Example

```python
from parinfinity.models.get_whatsapp_template_response import GetWhatsappTemplateResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetWhatsappTemplateResponse from a JSON string
get_whatsapp_template_response_instance = GetWhatsappTemplateResponse.from_json(json)
# print the JSON string representation of the object
print(GetWhatsappTemplateResponse.to_json())

# convert the object into a dict
get_whatsapp_template_response_dict = get_whatsapp_template_response_instance.to_dict()
# create an instance of GetWhatsappTemplateResponse from a dict
get_whatsapp_template_response_from_dict = GetWhatsappTemplateResponse.from_dict(get_whatsapp_template_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


