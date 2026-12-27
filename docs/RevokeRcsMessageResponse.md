# RevokeRcsMessageResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**revoked** | **bool** |  | 

## Example

```python
from parinfinity.models.revoke_rcs_message_response import RevokeRcsMessageResponse

# TODO update the JSON string below
json = "{}"
# create an instance of RevokeRcsMessageResponse from a JSON string
revoke_rcs_message_response_instance = RevokeRcsMessageResponse.from_json(json)
# print the JSON string representation of the object
print(RevokeRcsMessageResponse.to_json())

# convert the object into a dict
revoke_rcs_message_response_dict = revoke_rcs_message_response_instance.to_dict()
# create an instance of RevokeRcsMessageResponse from a dict
revoke_rcs_message_response_from_dict = RevokeRcsMessageResponse.from_dict(revoke_rcs_message_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


