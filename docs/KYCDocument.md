# KYCDocument


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**kyc_type** | **str** | The document type (&#x60;GET /kyc/types/&#x60;). | [optional] 
**file_type** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.kyc_document import KYCDocument

# TODO update the JSON string below
json = "{}"
# create an instance of KYCDocument from a JSON string
kyc_document_instance = KYCDocument.from_json(json)
# print the JSON string representation of the object
print(KYCDocument.to_json())

# convert the object into a dict
kyc_document_dict = kyc_document_instance.to_dict()
# create an instance of KYCDocument from a dict
kyc_document_from_dict = KYCDocument.from_dict(kyc_document_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


