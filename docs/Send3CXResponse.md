# Send3CXResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**Send3CXResponseData**](Send3CXResponseData.md) |  | [optional] 

## Example

```python
from parinfinity.models.send3_cx_response import Send3CXResponse

# TODO update the JSON string below
json = "{}"
# create an instance of Send3CXResponse from a JSON string
send3_cx_response_instance = Send3CXResponse.from_json(json)
# print the JSON string representation of the object
print(Send3CXResponse.to_json())

# convert the object into a dict
send3_cx_response_dict = send3_cx_response_instance.to_dict()
# create an instance of Send3CXResponse from a dict
send3_cx_response_from_dict = Send3CXResponse.from_dict(send3_cx_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


