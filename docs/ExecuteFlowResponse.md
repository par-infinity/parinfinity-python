# ExecuteFlowResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | 
**message** | **str** |  | 

## Example

```python
from parinfinity.models.execute_flow_response import ExecuteFlowResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ExecuteFlowResponse from a JSON string
execute_flow_response_instance = ExecuteFlowResponse.from_json(json)
# print the JSON string representation of the object
print(ExecuteFlowResponse.to_json())

# convert the object into a dict
execute_flow_response_dict = execute_flow_response_instance.to_dict()
# create an instance of ExecuteFlowResponse from a dict
execute_flow_response_from_dict = ExecuteFlowResponse.from_dict(execute_flow_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


