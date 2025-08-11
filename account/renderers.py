from rest_framework.renderers import JSONRenderer
import json
class UserRenderer(JSONRenderer):

    charset= 'utf-8'

    def render(self, data, accepted_media_type=None, renderer_context=None):

        response=''
        if 'ErrorDetail' in data:
            response=json.dumps({'errors': data})
        else:
            response=json.dumps(data)    
        return response

