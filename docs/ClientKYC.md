# ClientKYC

An `individual` KYC has no company fields; a `business` KYC has no `personal_tax_id`, `passport_number` and `country_residence`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | For both Business and Individual | [optional] 
**kyc_type** | **str** | For both Business and Individual | [optional] 
**date_submitted** | **str** | For both Business and Individual | [optional] 
**expiry_date** | **str** | For both Business and Individual | [optional] 
**first_name** | **str** | For both Business and Individual | [optional] 
**last_name** | **str** | For both Business and Individual | [optional] 
**phone_number** | **str** | For both Business and Individual | [optional] 
**email_id** | **str** | For both Business and Individual | [optional] 
**personal_tax_id** | **str** | For Individual | [optional] 
**passport_number** | **str** | For Individual | [optional] 
**country_residence** | **str** | For both Business and Individual | [optional] 
**birth_place** | **str** | For both Business and Individual | [optional] 
**date_of_birth** | **str** | For both Business and Individual | [optional] 
**company_name** | **str** | For business | [optional] 
**registration_number** | **str** | For business | [optional] 
**tax_number** | **str** | For business | [optional] 
**country_of_incorporation** | **str** | For business | [optional] 
**company_website** | **str** | For business | [optional] 
**company_address** | **str** | For business | [optional] 
**description** | **str** | For business | [optional] 
**national_id_number** | **str** | For business | [optional] 
**status** | **str** | For both Business and Individual | [optional] 
**tax_id** | **str** | Business only. | [optional] 
**docs** | [**List[KYCDocument]**](KYCDocument.md) | The uploaded documents. | [optional] 

## Example

```python
from parinfinity.models.client_kyc import ClientKYC

# TODO update the JSON string below
json = "{}"
# create an instance of ClientKYC from a JSON string
client_kyc_instance = ClientKYC.from_json(json)
# print the JSON string representation of the object
print(ClientKYC.to_json())

# convert the object into a dict
client_kyc_dict = client_kyc_instance.to_dict()
# create an instance of ClientKYC from a dict
client_kyc_from_dict = ClientKYC.from_dict(client_kyc_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


