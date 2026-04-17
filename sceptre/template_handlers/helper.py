import logging
import os
import sys
import traceback
import json

from importlib.machinery import SourceFileLoader
from jinja2 import Environment, select_autoescape, FileSystemLoader, StrictUndefined
from pathlib import Path

from sceptre.helpers import logging_level, write_debug_file
from sceptre.exceptions import (
    TemplateSceptreHandlerError,
    TemplateNotFoundError,
    SceptreException,
)
from sceptre.config import strategies

logger = logging.getLogger(__name__)

"""
Template handler helpers.
"""


def call_sceptre_handler(path, sceptre_user_data):
    """
    Calls the function `sceptre_handler` within templates that are python
    scripts.

    :param path: A path to the file.
    :type name: str
    :param sceptre_user_data: The sceptre_user_data parameter values.
    :type name: str
    :returns: The string returned from sceptre_handler in the template.
    :rtype: str
    :raises: IOError
    :raises: TemplateSceptreHandlerError
    """
    pass


def print_template_traceback(path):
    """
    Prints a stack trace, including only files which are inside a
    'templates' directory. The function is intended to give the operator
    instant feedback about why their templates are failing to compile.

    :param path: A path to the file.
    :type name: str
    :rtype: None
    """
    pass


def render_jinja_template(path, jinja_vars, j2_environment):
    """
    Renders a jinja template.

    Sceptre supports passing sceptre_user_data to JSON and YAML
    CloudFormation templates using Jinja2 templating.

    :param path: The path to the template file.
    :type path: str
    :param jinja_vars: Dict of variables to render into the template.
    :type jinja_vars: dict
    :param j2_environment: The jinja2 environment.
    :type stack_group_config: dict

    :returns: The body of the CloudFormation template.
    :rtype: str
    """
    pass
