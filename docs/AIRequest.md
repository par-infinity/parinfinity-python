# AIRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** |  | 
**model** | **str** |  | 
**state** | **str** |  | 
**currency** | **str** |  | 
**reserved** | **str** | Amount reserved from your balance, as decimal text. | 
**charged** | **str** | Amount charged, as decimal text; null until it is settled. | [optional] 
**usage** | [**AIUsage**](AIUsage.md) |  | [optional] 
**result** | **Dict[str, object]** | The answer of the model: &#x60;choices&#x60; for a chat completion, &#x60;text&#x60; for a transcription, with &#x60;model&#x60; &#x3D; the model you asked for. Null until the request is completed. | [optional] 
**error** | **str** | A short text when the request failed. | [optional] 

## Example

```python
from parinfinity.models.ai_request import AIRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AIRequest from a JSON string
ai_request_instance = AIRequest.from_json(json)
# print the JSON string representation of the object
print(AIRequest.to_json())

# convert the object into a dict
ai_request_dict = ai_request_instance.to_dict()
# create an instance of AIRequest from a dict
ai_request_from_dict = AIRequest.from_dict(ai_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


