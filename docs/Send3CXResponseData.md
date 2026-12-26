# Send3CXResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**record_type** | **str** |  | [optional] 
**direction** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**var_from** | [**Send3CXResponseDataFrom**](Send3CXResponseDataFrom.md) |  | [optional] 
**to** | [**List[Send3CXResponseDataToInner]**](Send3CXResponseDataToInner.md) |  | [optional] 
**text** | **str** |  | [optional] 
**received_at** | **datetime** |  | [optional] 

## Example

```python
from parinfinity.models.send3_cx_response_data import Send3CXResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of Send3CXResponseData from a JSON string
send3_cx_response_data_instance = Send3CXResponseData.from_json(json)
# print the JSON string representation of the object
print(Send3CXResponseData.to_json())

# convert the object into a dict
send3_cx_response_data_dict = send3_cx_response_data_instance.to_dict()
# create an instance of Send3CXResponseData from a dict
send3_cx_response_data_from_dict = Send3CXResponseData.from_dict(send3_cx_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


