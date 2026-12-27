# AIModel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The value for &#x60;model&#x60;. | 
**object** | **str** |  | 
**created** | **int** |  | 
**owned_by** | **str** |  | 
**name** | **str** | Name of the model. | [optional] 
**endpoints** | **List[str]** | Where the model can be used. | [optional] 

## Example

```python
from parinfinity.models.ai_model import AIModel

# TODO update the JSON string below
json = "{}"
# create an instance of AIModel from a JSON string
ai_model_instance = AIModel.from_json(json)
# print the JSON string representation of the object
print(AIModel.to_json())

# convert the object into a dict
ai_model_dict = ai_model_instance.to_dict()
# create an instance of AIModel from a dict
ai_model_from_dict = AIModel.from_dict(ai_model_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


