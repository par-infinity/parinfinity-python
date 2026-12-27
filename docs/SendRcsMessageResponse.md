# SendRcsMessageResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**status** | **str** |  | 
**error** | **str** |  | [optional] 
**error_code** | **str** | Google&#39;s HTTP status, empty when there is no error or no answer | [optional] 

## Example

```python
from parinfinity.models.send_rcs_message_response import SendRcsMessageResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SendRcsMessageResponse from a JSON string
send_rcs_message_response_instance = SendRcsMessageResponse.from_json(json)
# print the JSON string representation of the object
print(SendRcsMessageResponse.to_json())

# convert the object into a dict
send_rcs_message_response_dict = send_rcs_message_response_instance.to_dict()
# create an instance of SendRcsMessageResponse from a dict
send_rcs_message_response_from_dict = SendRcsMessageResponse.from_dict(send_rcs_message_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


