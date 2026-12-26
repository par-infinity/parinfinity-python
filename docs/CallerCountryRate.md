# CallerCountryRate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rate** | **float** | Price per minute in the currency of the package. | 
**caller_countries** | **List[str]** | ISO codes of the caller&#39;s country; \&quot;other\&quot; means every country that is not listed. | 

## Example

```python
from parinfinity.models.caller_country_rate import CallerCountryRate

# TODO update the JSON string below
json = "{}"
# create an instance of CallerCountryRate from a JSON string
caller_country_rate_instance = CallerCountryRate.from_json(json)
# print the JSON string representation of the object
print(CallerCountryRate.to_json())

# convert the object into a dict
caller_country_rate_dict = caller_country_rate_instance.to_dict()
# create an instance of CallerCountryRate from a dict
caller_country_rate_from_dict = CallerCountryRate.from_dict(caller_country_rate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


