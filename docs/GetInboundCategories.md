# GetInboundCategories


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[NumberCategory]**](NumberCategory.md) |  | 
**total_count** | **int** |  | 

## Example

```python
from parinfinity.models.get_inbound_categories import GetInboundCategories

# TODO update the JSON string below
json = "{}"
# create an instance of GetInboundCategories from a JSON string
get_inbound_categories_instance = GetInboundCategories.from_json(json)
# print the JSON string representation of the object
print(GetInboundCategories.to_json())

# convert the object into a dict
get_inbound_categories_dict = get_inbound_categories_instance.to_dict()
# create an instance of GetInboundCategories from a dict
get_inbound_categories_from_dict = GetInboundCategories.from_dict(get_inbound_categories_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


