# GetClientKYCs


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ClientKYC]**](ClientKYC.md) |  | 
**total_count** | **int** |  | 
**paging** | [**Paging**](Paging.md) |  | [optional] 

## Example

```python
from parinfinity.models.get_client_kycs import GetClientKYCs

# TODO update the JSON string below
json = "{}"
# create an instance of GetClientKYCs from a JSON string
get_client_kycs_instance = GetClientKYCs.from_json(json)
# print the JSON string representation of the object
print(GetClientKYCs.to_json())

# convert the object into a dict
get_client_kycs_dict = get_client_kycs_instance.to_dict()
# create an instance of GetClientKYCs from a dict
get_client_kycs_from_dict = GetClientKYCs.from_dict(get_client_kycs_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


