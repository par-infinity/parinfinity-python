# RcsMessageStatusResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**RcsMessageStatus**](RcsMessageStatus.md) |  | 

## Example

```python
from parinfinity.models.rcs_message_status_response import RcsMessageStatusResponse

# TODO update the JSON string below
json = "{}"
# create an instance of RcsMessageStatusResponse from a JSON string
rcs_message_status_response_instance = RcsMessageStatusResponse.from_json(json)
# print the JSON string representation of the object
print(RcsMessageStatusResponse.to_json())

# convert the object into a dict
rcs_message_status_response_dict = rcs_message_status_response_instance.to_dict()
# create an instance of RcsMessageStatusResponse from a dict
rcs_message_status_response_from_dict = RcsMessageStatusResponse.from_dict(rcs_message_status_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


