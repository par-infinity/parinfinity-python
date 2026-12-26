# WhatsappTemplateDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**template_id** | **str** |  | [optional] 
**template_name** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**category** | **str** |  | [optional] 
**language** | **str** |  | [optional] 
**business_id** | **str** |  | [optional] 
**components** | **List[Dict[str, object]]** | The header, body, footer and buttons the template has, in the format of the WhatsApp Business API. | [optional] 

## Example

```python
from parinfinity.models.whatsapp_template_details import WhatsappTemplateDetails

# TODO update the JSON string below
json = "{}"
# create an instance of WhatsappTemplateDetails from a JSON string
whatsapp_template_details_instance = WhatsappTemplateDetails.from_json(json)
# print the JSON string representation of the object
print(WhatsappTemplateDetails.to_json())

# convert the object into a dict
whatsapp_template_details_dict = whatsapp_template_details_instance.to_dict()
# create an instance of WhatsappTemplateDetails from a dict
whatsapp_template_details_from_dict = WhatsappTemplateDetails.from_dict(whatsapp_template_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


