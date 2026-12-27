# ListRcsTemplatesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[RcsTemplate]**](RcsTemplate.md) |  | 

## Example

```python
from parinfinity.models.list_rcs_templates_response import ListRcsTemplatesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ListRcsTemplatesResponse from a JSON string
list_rcs_templates_response_instance = ListRcsTemplatesResponse.from_json(json)
# print the JSON string representation of the object
print(ListRcsTemplatesResponse.to_json())

# convert the object into a dict
list_rcs_templates_response_dict = list_rcs_templates_response_instance.to_dict()
# create an instance of ListRcsTemplatesResponse from a dict
list_rcs_templates_response_from_dict = ListRcsTemplatesResponse.from_dict(list_rcs_templates_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


