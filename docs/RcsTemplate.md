# RcsTemplate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**template_id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**traffic_type** | **str** |  | [optional] 
**variables** | **int** | How many variables it needs | [optional] 
**message** | **object** | The message, with the fields of **Send an RCS message** | [optional] 

## Example

```python
from parinfinity.models.rcs_template import RcsTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of RcsTemplate from a JSON string
rcs_template_instance = RcsTemplate.from_json(json)
# print the JSON string representation of the object
print(RcsTemplate.to_json())

# convert the object into a dict
rcs_template_dict = rcs_template_instance.to_dict()
# create an instance of RcsTemplate from a dict
rcs_template_from_dict = RcsTemplate.from_dict(rcs_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


