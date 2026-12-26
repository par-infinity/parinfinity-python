# UploadKYCDocumentResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**media_id** | **str** |  | 

## Example

```python
from parinfinity.models.upload_kyc_document_response import UploadKYCDocumentResponse

# TODO update the JSON string below
json = "{}"
# create an instance of UploadKYCDocumentResponse from a JSON string
upload_kyc_document_response_instance = UploadKYCDocumentResponse.from_json(json)
# print the JSON string representation of the object
print(UploadKYCDocumentResponse.to_json())

# convert the object into a dict
upload_kyc_document_response_dict = upload_kyc_document_response_instance.to_dict()
# create an instance of UploadKYCDocumentResponse from a dict
upload_kyc_document_response_from_dict = UploadKYCDocumentResponse.from_dict(upload_kyc_document_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


