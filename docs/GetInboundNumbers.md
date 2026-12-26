# GetInboundNumbers


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ClientNumber]**](ClientNumber.md) |  | 
**total_count** | **int** |  | 
**paging** | [**Paging**](Paging.md) |  | [optional] 

## Example

```python
from parinfinity.models.get_inbound_numbers import GetInboundNumbers

# TODO update the JSON string below
json = "{}"
# create an instance of GetInboundNumbers from a JSON string
get_inbound_numbers_instance = GetInboundNumbers.from_json(json)
# print the JSON string representation of the object
print(GetInboundNumbers.to_json())

# convert the object into a dict
get_inbound_numbers_dict = get_inbound_numbers_instance.to_dict()
# create an instance of GetInboundNumbers from a dict
get_inbound_numbers_from_dict = GetInboundNumbers.from_dict(get_inbound_numbers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


