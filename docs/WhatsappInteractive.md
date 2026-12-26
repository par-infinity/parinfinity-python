# WhatsappInteractive


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**interactive_id** | **str** |  | [optional] 
**interactive_name** | **str** |  | [optional] 
**interactive_type** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.whatsapp_interactive import WhatsappInteractive

# TODO update the JSON string below
json = "{}"
# create an instance of WhatsappInteractive from a JSON string
whatsapp_interactive_instance = WhatsappInteractive.from_json(json)
# print the JSON string representation of the object
print(WhatsappInteractive.to_json())

# convert the object into a dict
whatsapp_interactive_dict = whatsapp_interactive_instance.to_dict()
# create an instance of WhatsappInteractive from a dict
whatsapp_interactive_from_dict = WhatsappInteractive.from_dict(whatsapp_interactive_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


