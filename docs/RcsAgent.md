# RcsAgent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.rcs_agent import RcsAgent

# TODO update the JSON string below
json = "{}"
# create an instance of RcsAgent from a JSON string
rcs_agent_instance = RcsAgent.from_json(json)
# print the JSON string representation of the object
print(RcsAgent.to_json())

# convert the object into a dict
rcs_agent_dict = rcs_agent_instance.to_dict()
# create an instance of RcsAgent from a dict
rcs_agent_from_dict = RcsAgent.from_dict(rcs_agent_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


