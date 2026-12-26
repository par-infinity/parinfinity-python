# Send3CXResponseDataToInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**phone_number** | **str** |  | [optional] 
**status** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.send3_cx_response_data_to_inner import Send3CXResponseDataToInner

# TODO update the JSON string below
json = "{}"
# create an instance of Send3CXResponseDataToInner from a JSON string
send3_cx_response_data_to_inner_instance = Send3CXResponseDataToInner.from_json(json)
# print the JSON string representation of the object
print(Send3CXResponseDataToInner.to_json())

# convert the object into a dict
send3_cx_response_data_to_inner_dict = send3_cx_response_data_to_inner_instance.to_dict()
# create an instance of Send3CXResponseDataToInner from a dict
send3_cx_response_data_to_inner_from_dict = Send3CXResponseDataToInner.from_dict(send3_cx_response_data_to_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


