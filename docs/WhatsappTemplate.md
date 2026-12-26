# WhatsappTemplate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**template_id** | **str** |  | [optional] 
**template_name** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**category** | **str** |  | [optional] 
**language** | **str** |  | [optional] 
**business_id** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.whatsapp_template import WhatsappTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of WhatsappTemplate from a JSON string
whatsapp_template_instance = WhatsappTemplate.from_json(json)
# print the JSON string representation of the object
print(WhatsappTemplate.to_json())

# convert the object into a dict
whatsapp_template_dict = whatsapp_template_instance.to_dict()
# create an instance of WhatsappTemplate from a dict
whatsapp_template_from_dict = WhatsappTemplate.from_dict(whatsapp_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


