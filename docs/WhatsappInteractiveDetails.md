# WhatsappInteractiveDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**interactive_id** | **str** |  | [optional] 
**interactive_name** | **str** |  | [optional] 
**interactive_type** | **str** |  | [optional] 
**interactive** | **List[Dict[str, object]]** | The header, body, footer and action the message has, in the format of the WhatsApp Business API. | [optional] 

## Example

```python
from parinfinity.models.whatsapp_interactive_details import WhatsappInteractiveDetails

# TODO update the JSON string below
json = "{}"
# create an instance of WhatsappInteractiveDetails from a JSON string
whatsapp_interactive_details_instance = WhatsappInteractiveDetails.from_json(json)
# print the JSON string representation of the object
print(WhatsappInteractiveDetails.to_json())

# convert the object into a dict
whatsapp_interactive_details_dict = whatsapp_interactive_details_instance.to_dict()
# create an instance of WhatsappInteractiveDetails from a dict
whatsapp_interactive_details_from_dict = WhatsappInteractiveDetails.from_dict(whatsapp_interactive_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


