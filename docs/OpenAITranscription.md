# OpenAITranscription


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** |  | 
**task** | **str** | This and the next fields only with &#x60;verbose_json&#x60;. | [optional] 
**language** | **str** |  | [optional] 
**duration** | **float** |  | [optional] 
**segments** | **List[Dict[str, object]]** |  | [optional] 
**words** | **List[Dict[str, object]]** |  | [optional] 

## Example

```python
from parinfinity.models.open_ai_transcription import OpenAITranscription

# TODO update the JSON string below
json = "{}"
# create an instance of OpenAITranscription from a JSON string
open_ai_transcription_instance = OpenAITranscription.from_json(json)
# print the JSON string representation of the object
print(OpenAITranscription.to_json())

# convert the object into a dict
open_ai_transcription_dict = open_ai_transcription_instance.to_dict()
# create an instance of OpenAITranscription from a dict
open_ai_transcription_from_dict = OpenAITranscription.from_dict(open_ai_transcription_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


