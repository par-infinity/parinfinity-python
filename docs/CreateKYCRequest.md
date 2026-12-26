# CreateKYCRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kyc_type** | **str** |  | 
**first_name** | **str** |  | 
**last_name** | **str** |  | 
**phone_number** | **str** |  | 
**email_id** | **str** |  | 
**personal_tax_id** | **str** | Required for &#x60;individual&#x60;. | [optional] 
**passport_number** | **str** | Required for &#x60;individual&#x60;. | [optional] 
**country_residence** | **str** | Required for &#x60;individual&#x60;. Country name. | [optional] 
**birth_place** | **str** | Country name. | 
**date_of_birth** | **str** | YYYY-MM-DD | 
**company_name** | **str** | Required for &#x60;business&#x60;. | [optional] 
**registration_number** | **str** | Required for &#x60;business&#x60;. | [optional] 
**tax_number** | **str** | Required for &#x60;business&#x60;. | [optional] 
**country_of_incorporation** | **str** | Required for &#x60;business&#x60;. Country name. | [optional] 
**company_website** | **str** | Optional, &#x60;business&#x60; only. | [optional] 
**company_address** | **str** | Required for &#x60;business&#x60;. | [optional] 
**description** | **str** | Optional, &#x60;business&#x60; only. | [optional] 
**tax_id** | **str** | Required for &#x60;business&#x60;. | [optional] 
**national_id_number** | **str** | Required for &#x60;business&#x60;. | [optional] 

## Example

```python
from parinfinity.models.create_kyc_request import CreateKYCRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateKYCRequest from a JSON string
create_kyc_request_instance = CreateKYCRequest.from_json(json)
# print the JSON string representation of the object
print(CreateKYCRequest.to_json())

# convert the object into a dict
create_kyc_request_dict = create_kyc_request_instance.to_dict()
# create an instance of CreateKYCRequest from a dict
create_kyc_request_from_dict = CreateKYCRequest.from_dict(create_kyc_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


