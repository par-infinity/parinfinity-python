# Send3CXRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** | One of your numbers forwarded to 3CX, E.164. | 
**to** | [**Send3CXRequestTo**](Send3CXRequestTo.md) |  | 
**text** | **str** |  | 

## Example

```python
from parinfinity.models.send3_cx_request import Send3CXRequest

# TODO update the JSON string below
json = "{}"
# create an instance of Send3CXRequest from a JSON string
send3_cx_request_instance = Send3CXRequest.from_json(json)
# print the JSON string representation of the object
print(Send3CXRequest.to_json())

# convert the object into a dict
send3_cx_request_dict = send3_cx_request_instance.to_dict()
# create an instance of Send3CXRequest from a dict
send3_cx_request_from_dict = Send3CXRequest.from_dict(send3_cx_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


