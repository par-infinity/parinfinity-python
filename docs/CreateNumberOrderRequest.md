# CreateNumberOrderRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**package_id** | **str** |  | 
**category_id** | **str** | The &#x60;category_id&#x60; of the package from &#x60;GET /inbound/packages/&#x60;, for a bundle \&quot;&lt;category id&gt;__&lt;plan&gt;\&quot;. | 
**quantity** | **float** |  | [optional] 
**channels** | **float** | Channels per number, at most the included plus the extra channels of the package (&#x60;max_channels&#x60; of a bundle). Leave it out or send &#x60;0&#x60; for the included channels; fewer than included also gives the included channels. More answers &#x60;403&#x60; with the allowed maximum.  | [optional] 
**kyc_id** | **str** |  | 
**voice_forward_type** | **str** | &#x60;inbound_trunk&#x60;: voice_forward_destination is the trunk_id of one of your inbound trunks (&#x60;ip&#x60; also accepts a trunk_id, or an IPv4 address). | [optional] 
**voice_forward_destination** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.create_number_order_request import CreateNumberOrderRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateNumberOrderRequest from a JSON string
create_number_order_request_instance = CreateNumberOrderRequest.from_json(json)
# print the JSON string representation of the object
print(CreateNumberOrderRequest.to_json())

# convert the object into a dict
create_number_order_request_dict = create_number_order_request_instance.to_dict()
# create an instance of CreateNumberOrderRequest from a dict
create_number_order_request_from_dict = CreateNumberOrderRequest.from_dict(create_number_order_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


