import hmac
import time
import base64
import hashlib
import datetime
import requests
import logging
import re
from urllib import parse
from collections import OrderedDict
from amazon_pay.payment_response import PaymentResponse, PaymentErrorResponse


class PaymentRequest:

    logger = logging.getLogger('__amazon_pay_sdk__')
    logger.addHandler(logging.NullHandler())

    """Parses request, generates signature and parameter string, posts
    request to Amazon, and returns result.
    """

    def __init__(self, params, config):
        """
        Parameters
        ----------
        params : dictionary, required
            Dictionary containing keys passed from the _operation method. Each
            API call fills this dictionary so you shouldn't need to modify this.
            The keys will vary depending on the API call.

        config : dictionary, required
            Dictionary containing configuration information.
            Required keys: mws_access_key, mws_secret_key, api_version,
                merchant_id, mws_endpoint, headers, handle_throttle
        """
        self.success = False
        self.response = None
        self.mws_access_key = config['mws_access_key']
        self.mws_secret_key = config['mws_secret_key']
        self.merchant_id = config['merchant_id']
        self.handle_throttle = config['handle_throttle']

        self._retry_time = 0
        self._params = params
        self._api_version = config['api_version']
        self._mws_endpoint = config['mws_endpoint']
        self._headers = config['headers']
        self._should_throttle = False

    def _sign(self, string_to_sign):
        """Generate the signature for the request"""
        pass

    def _querystring(self, params):
        """Generate the querystring to be posted to the MWS endpoint

        Required parameters for every API call.

        AWSAccessKeyId: Your Amazon MWS account is identified by your access key,
            which Amazon MWS uses to look up your secret key.

        SignatureMethod: The HMAC hash algorithm you are using to calculate your
            signature. Both HmacSHA256 and HmacSHA1 are supported hash algorithms,
            but Amazon recommends using HmacSHA256.

        SignatureVersion: Which signature version is being used. This is Amazon
            MWS-specific information that tells Amazon MWS the algorithm you used
            to form the string that is the basis of the signature. For Amazon MWS,
            this value is currently SignatureVersion=2.

        Version: The version of the API section being called.

        Timestamp: Each request must contain the timestamp of the request. The
            Timestamp attribute must contain the client's machine time in
            ISO8601 format; requests with a timestamp significantly different
            (15 minutes) than the receiving machine's clock will be rejected to
            help prevent replay attacks.

        SellerId: Your seller or merchant identifier.
        """
        pass

    def _request(self, retry_time):
        pass

    def send_post(self):
        """Call request to send to MWS endpoint and handle throttle if set."""
        pass
            
    def _sanitize_request_data(self, text):
        pass
    
    def _sanitize_response_data(self, text):
        pass
