# ListWhatsappInteractivesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[WhatsappInteractive]**](WhatsappInteractive.md) |  | 

## Example

```python
from parinfinity.models.list_whatsapp_interactives_response import ListWhatsappInteractivesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ListWhatsappInteractivesResponse from a JSON string
list_whatsapp_interactives_response_instance = ListWhatsappInteractivesResponse.from_json(json)
# print the JSON string representation of the object
print(ListWhatsappInteractivesResponse.to_json())

# convert the object into a dict
list_whatsapp_interactives_response_dict = list_whatsapp_interactives_response_instance.to_dict()
# create an instance of ListWhatsappInteractivesResponse from a dict
list_whatsapp_interactives_response_from_dict = ListWhatsappInteractivesResponse.from_dict(list_whatsapp_interactives_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


