import re
import json
import xml.etree.ElementTree as et
from collections import defaultdict


class PaymentResponse:

    """Base class for all OffAmazonPayments responses

    Parameters
    ----------
    xml : string
        XML response from Amazon.


    Properties
    ----------
    root : string
        Root XML node.

    ns : string
        XML namespace.

    success : boolean
        Success or failure of the API call.

    response : Response
        Holds the response type for the API call.

    xml : string
        XML response from Amazon.
    """

    def __init__(self, xml):
        """Initialize response"""
        self.success = True
        self._xml = xml
        try:
            self._root = et.fromstring(xml)
            self._ns = self._namespace(self._root)
            self._response_type = self._root.tag.replace(self._ns, '')
        except:
            raise ValueError('Invalid XML.')

        """There is a bug where 'eu' endpoint returns ErrorResponse XML node
        'RequestID' with capital 'ID'. 'na' endpoint returns 'RequestId'
        """
        try:
            if self._root.find('.//{}RequestId'.format(self._ns)) is None:
                self.request_id = self._root.find(
                    './/{}RequestID'.format(self._ns)).text
            else:
                self.request_id = self._root.find(
                    './/{}RequestId'.format(self._ns)).text
        except:
            self.request_id = None

    def _namespace(self, element):
        """Get XML namespace"""
        pass

    def to_xml(self):
        """Return XML"""
        pass

    def to_json(self):
        """Return JSON"""
        pass

    def to_dict(self):
        """Return Dictionary"""
        pass

    def _etree_to_dict(self, t):
        """Convert XML to Dictionary"""
        pass


class PaymentErrorResponse(PaymentResponse):

    """Error response subclass"""

    def __init__(self, xml):

        super(PaymentErrorResponse, self).__init__(xml)
        self.success = False
