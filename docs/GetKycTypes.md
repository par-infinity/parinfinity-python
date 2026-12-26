# GetKycTypes


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[KycType]**](KycType.md) |  | 
**total_count** | **int** |  | 

## Example

```python
from parinfinity.models.get_kyc_types import GetKycTypes

# TODO update the JSON string below
json = "{}"
# create an instance of GetKycTypes from a JSON string
get_kyc_types_instance = GetKycTypes.from_json(json)
# print the JSON string representation of the object
print(GetKycTypes.to_json())

# convert the object into a dict
get_kyc_types_dict = get_kyc_types_instance.to_dict()
# create an instance of GetKycTypes from a dict
get_kyc_types_from_dict = GetKycTypes.from_dict(get_kyc_types_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


