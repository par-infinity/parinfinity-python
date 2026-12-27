# SendRcsMessageRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** | The ID of your RCS agent, with or without &#x60;@rbm.goog&#x60; | 
**to** | **str** | Number in international format | 
**message_type** | **str** |  | 
**traffic_type** | **str** | Required, except for a template (then it replaces the template&#39;s own) | [optional] 
**ttl** | **int** | Seconds after which an undelivered message is taken back (6 seconds to 15 days). Without it Google keeps trying. | [optional] 
**message** | **str** |  | [optional] 
**media_id** | **str** |  | [optional] 
**link** | **str** | Public link of the file | [optional] 
**thumbnail** | **str** | Public link of a small preview image (up to 100 kB) | [optional] 
**card** | [**RcsCard**](RcsCard.md) |  | [optional] 
**cards** | [**List[RcsCard]**](RcsCard.md) |  | [optional] 
**card_width** | **str** | Only for &#x60;carousel&#x60; | [optional] [default to 'medium']
**fit** | **bool** | For &#x60;card&#x60; (vertical) and &#x60;carousel&#x60;. &#x60;true&#x60; shows the whole image or video instead of cropping it. | [optional] [default to False]
**template_id** | **str** |  | [optional] 
**variables** | **List[str]** | The values for &#x60;{{1}}&#x60;, &#x60;{{2}}&#x60; and so on, in this order | [optional] 
**suggestions** | [**List[RcsSuggestion]**](RcsSuggestion.md) |  | [optional] 

## Example

```python
from parinfinity.models.send_rcs_message_request import SendRcsMessageRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SendRcsMessageRequest from a JSON string
send_rcs_message_request_instance = SendRcsMessageRequest.from_json(json)
# print the JSON string representation of the object
print(SendRcsMessageRequest.to_json())

# convert the object into a dict
send_rcs_message_request_dict = send_rcs_message_request_instance.to_dict()
# create an instance of SendRcsMessageRequest from a dict
send_rcs_message_request_from_dict = SendRcsMessageRequest.from_dict(send_rcs_message_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


