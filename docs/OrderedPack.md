# OrderedPack


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**country** | **str** |  | 
**destination** | **str** |  | 
**type** | **str** |  | 
**currency** | **str** |  | 
**nrc** | **float** |  | 
**mrc** | **float** |  | 
**voice_in** | **bool** |  | 
**voice_out** | **bool** |  | 
**sms_in** | **bool** |  | 
**sms_out** | **bool** |  | 

## Example

```python
from parinfinity.models.ordered_pack import OrderedPack

# TODO update the JSON string below
json = "{}"
# create an instance of OrderedPack from a JSON string
ordered_pack_instance = OrderedPack.from_json(json)
# print the JSON string representation of the object
print(OrderedPack.to_json())

# convert the object into a dict
ordered_pack_dict = ordered_pack_instance.to_dict()
# create an instance of OrderedPack from a dict
ordered_pack_from_dict = OrderedPack.from_dict(ordered_pack_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


