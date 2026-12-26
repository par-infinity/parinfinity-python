# SendEmailRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** | A mailbox of your account. | 
**to** | **List[str]** | Main recipients. &#x60;to&#x60;, &#x60;cc&#x60; and &#x60;bcc&#x60; together may have at most 20 addresses. | 
**cc** | **List[str]** | Optional. Copy recipients, visible to everyone who gets the email. | [optional] 
**bcc** | **List[str]** | Optional. Copy recipients the others do not see. | [optional] 
**subject** | **str** |  | [optional] [default to 'No Subject']
**message** | **str** | The body of the email, as plain text or HTML (see &#x60;message_type&#x60;). | 
**message_type** | **str** | &#x60;text&#x60;: &#x60;message&#x60; is sent as plain text. &#x60;html&#x60;: &#x60;message&#x60; is sent as HTML. | 
**attachments** | **List[str]** | Media Center IDs or &#x60;https://&#x60; links. | [optional] 
**file_names** | **List[Optional[str]]** | Optional. One name for each attachment, in the same order. | [optional] 

## Example

```python
from parinfinity.models.send_email_request import SendEmailRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SendEmailRequest from a JSON string
send_email_request_instance = SendEmailRequest.from_json(json)
# print the JSON string representation of the object
print(SendEmailRequest.to_json())

# convert the object into a dict
send_email_request_dict = send_email_request_instance.to_dict()
# create an instance of SendEmailRequest from a dict
send_email_request_from_dict = SendEmailRequest.from_dict(send_email_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


