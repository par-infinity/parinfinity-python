# CreateKYCResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** |  | 
**id** | **str** |  | 
**status** | **str** |  | 

## Example

```python
from parinfinity.models.create_kyc_response import CreateKYCResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CreateKYCResponse from a JSON string
create_kyc_response_instance = CreateKYCResponse.from_json(json)
# print the JSON string representation of the object
print(CreateKYCResponse.to_json())

# convert the object into a dict
create_kyc_response_dict = create_kyc_response_instance.to_dict()
# create an instance of CreateKYCResponse from a dict
create_kyc_response_from_dict = CreateKYCResponse.from_dict(create_kyc_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


