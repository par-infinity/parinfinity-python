# WhatsappNumber


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**phone_number** | **str** |  | [optional] 
**phone_number_id** | **str** |  | [optional] 
**quality_rating** | **str** |  | [optional] 
**number_status** | **str** |  | [optional] 
**assigned_department** | **str** |  | [optional] 
**business_id** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.whatsapp_number import WhatsappNumber

# TODO update the JSON string below
json = "{}"
# create an instance of WhatsappNumber from a JSON string
whatsapp_number_instance = WhatsappNumber.from_json(json)
# print the JSON string representation of the object
print(WhatsappNumber.to_json())

# convert the object into a dict
whatsapp_number_dict = whatsapp_number_instance.to_dict()
# create an instance of WhatsappNumber from a dict
whatsapp_number_from_dict = WhatsappNumber.from_dict(whatsapp_number_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


