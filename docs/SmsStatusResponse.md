# SmsStatusResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[SmsStatusItem]**](SmsStatusItem.md) |  | [optional] 
**not_found** | **List[str]** |  | [optional] 

## Example

```python
from parinfinity.models.sms_status_response import SmsStatusResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SmsStatusResponse from a JSON string
sms_status_response_instance = SmsStatusResponse.from_json(json)
# print the JSON string representation of the object
print(SmsStatusResponse.to_json())

# convert the object into a dict
sms_status_response_dict = sms_status_response_instance.to_dict()
# create an instance of SmsStatusResponse from a dict
sms_status_response_from_dict = SmsStatusResponse.from_dict(sms_status_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


