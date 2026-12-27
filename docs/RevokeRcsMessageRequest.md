# RevokeRcsMessageRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message_id** | **str** |  | 

## Example

```python
from parinfinity.models.revoke_rcs_message_request import RevokeRcsMessageRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RevokeRcsMessageRequest from a JSON string
revoke_rcs_message_request_instance = RevokeRcsMessageRequest.from_json(json)
# print the JSON string representation of the object
print(RevokeRcsMessageRequest.to_json())

# convert the object into a dict
revoke_rcs_message_request_dict = revoke_rcs_message_request_instance.to_dict()
# create an instance of RevokeRcsMessageRequest from a dict
revoke_rcs_message_request_from_dict = RevokeRcsMessageRequest.from_dict(revoke_rcs_message_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


