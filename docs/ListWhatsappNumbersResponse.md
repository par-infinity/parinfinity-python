# ListWhatsappNumbersResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[WhatsappNumber]**](WhatsappNumber.md) |  | 

## Example

```python
from parinfinity.models.list_whatsapp_numbers_response import ListWhatsappNumbersResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ListWhatsappNumbersResponse from a JSON string
list_whatsapp_numbers_response_instance = ListWhatsappNumbersResponse.from_json(json)
# print the JSON string representation of the object
print(ListWhatsappNumbersResponse.to_json())

# convert the object into a dict
list_whatsapp_numbers_response_dict = list_whatsapp_numbers_response_instance.to_dict()
# create an instance of ListWhatsappNumbersResponse from a dict
list_whatsapp_numbers_response_from_dict = ListWhatsappNumbersResponse.from_dict(list_whatsapp_numbers_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


