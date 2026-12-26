# ListWhatsappBusinessesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[WhatsappBusiness]**](WhatsappBusiness.md) |  | 

## Example

```python
from parinfinity.models.list_whatsapp_businesses_response import ListWhatsappBusinessesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ListWhatsappBusinessesResponse from a JSON string
list_whatsapp_businesses_response_instance = ListWhatsappBusinessesResponse.from_json(json)
# print the JSON string representation of the object
print(ListWhatsappBusinessesResponse.to_json())

# convert the object into a dict
list_whatsapp_businesses_response_dict = list_whatsapp_businesses_response_instance.to_dict()
# create an instance of ListWhatsappBusinessesResponse from a dict
list_whatsapp_businesses_response_from_dict = ListWhatsappBusinessesResponse.from_dict(list_whatsapp_businesses_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


