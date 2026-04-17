# -*- coding: utf-8 -*-
import pathlib
import tempfile
import sceptre.template_handlers.helper as helper

from sceptre.exceptions import UnsupportedTemplateFileTypeError
from sceptre.template_handlers import TemplateHandler


class S3(TemplateHandler):
    """
    Template handler that can resolve templates from S3.  Raw CFN templates
    with extension (.json, .yaml, .template) are deployed directly from memory
    while references to jinja (.j2) and python (.py) templates are downloaded,
    transformed into CFN templates then deployed to AWS.
    """

    def __init__(self, *args, **kwargs):
        super(S3, self).__init__(*args, **kwargs)

    def schema(self):
        return {
            "type": "object",
            "properties": {"path": {"type": "string"}},
            "required": ["path"],
        }

    def handle(self):
        """
        handle template in S3 bucket
        """
        pass

    def _get_template(self, path):
        """
        Get template from S3 bucket

        :param path: The path to the object in the bucket
        :type: str
        :returns: The body of the CloudFormation template.
        :rtype: str
        """
        pass
