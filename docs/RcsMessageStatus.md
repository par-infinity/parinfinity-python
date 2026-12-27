# RcsMessageStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**var_from** | **str** |  | [optional] 
**to** | **str** |  | [optional] 
**message_type** | **str** |  | [optional] 
**traffic_type** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**error** | **str** |  | [optional] 
**error_code** | **str** |  | [optional] 
**sent_at** | **str** |  | [optional] 
**delivered_at** | **str** | Empty until it is delivered | [optional] 
**read_at** | **str** | Empty until it is read | [optional] 

## Example

```python
from parinfinity.models.rcs_message_status import RcsMessageStatus

# TODO update the JSON string below
json = "{}"
# create an instance of RcsMessageStatus from a JSON string
rcs_message_status_instance = RcsMessageStatus.from_json(json)
# print the JSON string representation of the object
print(RcsMessageStatus.to_json())

# convert the object into a dict
rcs_message_status_dict = rcs_message_status_instance.to_dict()
# create an instance of RcsMessageStatus from a dict
rcs_message_status_from_dict = RcsMessageStatus.from_dict(rcs_message_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


