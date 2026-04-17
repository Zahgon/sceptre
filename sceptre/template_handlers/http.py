# -*- coding: utf-8 -*-
import pathlib
import tempfile
from urllib.parse import urlparse

import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

import sceptre.template_handlers.helper as helper
from sceptre.exceptions import UnsupportedTemplateFileTypeError
from sceptre.template_handlers import TemplateHandler

HANDLER_OPTION_KEY = "http_template_handler"
HANDLER_RETRIES_OPTION_PARAM = "retries"
DEFAULT_RETRIES_OPTION = 5
HANDLER_TIMEOUT_OPTION_PARAM = "timeout"
DEFAULT_TIMEOUT_OPTION = 5


class Http(TemplateHandler):
    """
    Template handler that can resolve templates from the web.  Standard CFN templates
    with extension (.json, .yaml, .template) are deployed directly from memory
    while references to jinja (.j2) and python (.py) templates are downloaded,
    transformed into CFN templates then deployed to AWS.
    """

    def __init__(self, *args, **kwargs):
        super(Http, self).__init__(*args, **kwargs)

    def schema(self):
        return {
            "type": "object",
            "properties": {"url": {"type": "string"}},
            "required": ["url"],
        }

    def handle(self):
        """
        handle template from web
        """
        pass

    def _get_template(self, url: str, retries: int, timeout: int) -> str:
        """
        Get template from the web
        :param url: The url to the template
        :param retries: The number of retry attempts.
        :param timeout: The timeout for the session in seconds.
        :raises: :class:`requests.exceptions.HTTPError`: When a download error occurs
        """
        pass

    def _get_retry_session(
        self,
        retries,
        backoff_factor=0.3,
        status_forcelist=(429, 500, 502, 503, 504),
        session=None,
    ):
        """
        Get a request session with retries.  Retry options are explained in the request libraries
        https://urllib3.readthedocs.io/en/latest/reference/urllib3.util.html#module-urllib3.util.retry
        """
        pass

    def _get_handler_option(self, name, default):
        """
        Get the template handler options
        :param url: The option name
        :type: str
        :param default: The default value if option is not set.
        :rtype: int
        """
        pass
