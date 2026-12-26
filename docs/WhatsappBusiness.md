# WhatsappBusiness


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**business_id** | **str** |  | [optional] 
**business_name** | **str** |  | [optional] 
**message_template_namespace** | **str** |  | [optional] 
**user_timezone** | **str** |  | [optional] 
**business_manager_id** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.whatsapp_business import WhatsappBusiness

# TODO update the JSON string below
json = "{}"
# create an instance of WhatsappBusiness from a JSON string
whatsapp_business_instance = WhatsappBusiness.from_json(json)
# print the JSON string representation of the object
print(WhatsappBusiness.to_json())

# convert the object into a dict
whatsapp_business_dict = whatsapp_business_instance.to_dict()
# create an instance of WhatsappBusiness from a dict
whatsapp_business_from_dict = WhatsappBusiness.from_dict(whatsapp_business_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


