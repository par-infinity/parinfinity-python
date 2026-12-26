# NumberBundle

Sent only for numbers bought as a bundle.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**category_id** | **str** |  | [optional] 
**included_minutes** | **int** |  | [optional] 
**monthly_mrc** | **float** |  | [optional] 
**overage_per_minute** | **float** | Price per extra minute after the included minutes, for callers in the number&#39;s own country. | [optional] 
**caller_country_rates** | [**List[CallerCountryRate]**](CallerCountryRate.md) | Rates per extra minute, after the included minutes, for callers from other countries than the number&#39;s own, lowest rate first. Callers in the number&#39;s own country pay overage_per_minute, and so do callers from a country that is not listed when no entry holds \&quot;other\&quot;. Fixed when the number was ordered; left out for numbers ordered before these rates were published. | [optional] 
**commitment_months** | **int** |  | [optional] 
**commitment_start** | **str** |  | [optional] 
**commitment_end** | **str** |  | [optional] 

## Example

```python
from parinfinity.models.number_bundle import NumberBundle

# TODO update the JSON string below
json = "{}"
# create an instance of NumberBundle from a JSON string
number_bundle_instance = NumberBundle.from_json(json)
# print the JSON string representation of the object
print(NumberBundle.to_json())

# convert the object into a dict
number_bundle_dict = number_bundle_instance.to_dict()
# create an instance of NumberBundle from a dict
number_bundle_from_dict = NumberBundle.from_dict(number_bundle_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


