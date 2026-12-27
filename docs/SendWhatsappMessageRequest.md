# SendWhatsappMessageRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message_type** | **str** |  | 
**var_from** | **str** | One of your WhatsApp numbers (&#x60;phone_number&#x60;). | 
**to** | **str** | The number to send to, with country code. | 
**message** | **str** | Text. Required for &#x60;text&#x60;. | [optional] 
**preview_url** | **bool** | &#x60;text&#x60;: show a preview of a link in the text. | [optional] [default to True]
**longitude** | **str** | &#x60;location&#x60;, or a template with a location header. | [optional] 
**latitude** | **str** | &#x60;location&#x60;, or a template with a location header. | [optional] 
**location_name** | **str** |  | [optional] 
**location_address** | **str** |  | [optional] 
**media_id** | **str** | ID of a WhatsApp media file saved in the portal. | [optional] 
**link** | **str** | &#x60;https://&#x60; link to the file, when you do not use &#x60;media_id&#x60;. | [optional] 
**filename** | **str** | File name shown for a document. | [optional] 
**template_id** | **str** | Required for &#x60;template&#x60;. | [optional] 
**header_variable** | **str** |  | [optional] 
**body_variables** | **str** | Values of the template text, in order, separated by commas. For a template with named variables: in the order the names first appear in the text. | [optional] 
**url_variable** | **str** |  | [optional] 
**interactive_id** | **str** | Required for &#x60;interactive&#x60;. | [optional] 
**replied_by** | **str** | Optional. A name to store with the message. | [optional] 

## Example

```python
from parinfinity.models.send_whatsapp_message_request import SendWhatsappMessageRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SendWhatsappMessageRequest from a JSON string
send_whatsapp_message_request_instance = SendWhatsappMessageRequest.from_json(json)
# print the JSON string representation of the object
print(SendWhatsappMessageRequest.to_json())

# convert the object into a dict
send_whatsapp_message_request_dict = send_whatsapp_message_request_instance.to_dict()
# create an instance of SendWhatsappMessageRequest from a dict
send_whatsapp_message_request_from_dict = SendWhatsappMessageRequest.from_dict(send_whatsapp_message_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


