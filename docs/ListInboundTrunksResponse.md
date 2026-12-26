# ListInboundTrunksResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_count** | **int** |  | [optional] 
**data** | [**List[InboundTrunk]**](InboundTrunk.md) |  | [optional] 

## Example

```python
from parinfinity.models.list_inbound_trunks_response import ListInboundTrunksResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ListInboundTrunksResponse from a JSON string
list_inbound_trunks_response_instance = ListInboundTrunksResponse.from_json(json)
# print the JSON string representation of the object
print(ListInboundTrunksResponse.to_json())

# convert the object into a dict
list_inbound_trunks_response_dict = list_inbound_trunks_response_instance.to_dict()
# create an instance of ListInboundTrunksResponse from a dict
list_inbound_trunks_response_from_dict = ListInboundTrunksResponse.from_dict(list_inbound_trunks_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


