# ClientNumber


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bundle** | [**NumberBundle**](NumberBundle.md) |  | [optional] 
**channels** | **float** |  | [optional] 
**contract_period** | **float** |  | [optional] 
**destination_id** | **str** |  | [optional] 
**emergency** | **bool** |  | [optional] 
**fax** | **bool** |  | [optional] 
**id** | **str** |  | [optional] 
**number** | **str** |  | [optional] 
**order_id** | **str** |  | [optional] 
**package** | [**NumberPrice**](NumberPrice.md) |  | [optional] 
**pstn** | **bool** |  | [optional] 
**purchased_on** | **str** |  | [optional] 
**renewal_on** | **str** |  | [optional] 
**sms_in** | **bool** |  | [optional] 
**sms_out** | **bool** |  | [optional] 
**status** | **str** |  | [optional] 
**voice_forward_destination** | **str** |  | [optional] 
**voice_forward_type** | **str** |  | [optional] 
**voice_in** | **bool** |  | [optional] 
**voice_out** | **bool** |  | [optional] 

## Example

```python
from parinfinity.models.client_number import ClientNumber

# TODO update the JSON string below
json = "{}"
# create an instance of ClientNumber from a JSON string
client_number_instance = ClientNumber.from_json(json)
# print the JSON string representation of the object
print(ClientNumber.to_json())

# convert the object into a dict
client_number_dict = client_number_instance.to_dict()
# create an instance of ClientNumber from a dict
client_number_from_dict = ClientNumber.from_dict(client_number_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


