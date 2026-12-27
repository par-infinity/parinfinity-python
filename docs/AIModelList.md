# AIModelList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object** | **str** |  | 
**data** | [**List[AIModel]**](AIModel.md) |  | 

## Example

```python
from parinfinity.models.ai_model_list import AIModelList

# TODO update the JSON string below
json = "{}"
# create an instance of AIModelList from a JSON string
ai_model_list_instance = AIModelList.from_json(json)
# print the JSON string representation of the object
print(AIModelList.to_json())

# convert the object into a dict
ai_model_list_dict = ai_model_list_instance.to_dict()
# create an instance of AIModelList from a dict
ai_model_list_from_dict = AIModelList.from_dict(ai_model_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


