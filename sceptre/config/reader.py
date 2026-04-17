# -*- coding: utf-8 -*-

"""
sceptre.config

This module implements a ConfigReader class, which is responsible for reading
and constructing Stacks.
"""

import collections
import copy
import datetime
import fnmatch
import logging
import sys
import yaml
import json

from os import environ, path, walk
from typing import Set, Tuple
from pathlib import Path
from jinja2 import Environment
from jinja2 import StrictUndefined
from jinja2 import FileSystemLoader
from jinja2 import select_autoescape
from packaging.specifiers import SpecifierSet
from packaging.version import Version

from sceptre import __version__
from sceptre.exceptions import SceptreException
from sceptre.exceptions import DependencyDoesNotExistError
from sceptre.exceptions import InvalidConfigFileError
from sceptre.exceptions import InvalidSceptreDirectoryError
from sceptre.exceptions import VersionIncompatibleError
from sceptre.exceptions import ConfigFileNotFoundError
from sceptre.helpers import sceptreise_path, logging_level, write_debug_file
from sceptre.stack import Stack
from sceptre.config import strategies

ConfigAttributes = collections.namedtuple("Attributes", "required optional")


CONFIG_MERGE_STRATEGY_OVERRIDES = {
    "dependencies": strategies.LIST_STRATEGIES,
    "hooks": strategies.LIST_STRATEGIES,
    "notifications": strategies.LIST_STRATEGIES,
    "parameters": strategies.DICT_STRATEGIES,
    "sceptre_user_data": strategies.DICT_STRATEGIES,
    "stack_tags": strategies.DICT_STRATEGIES,
}

CONFIG_MERGE_STRATEGIES = {
    "dependencies": strategies.list_join,
    "dependencies_inheritance": strategies.child_or_parent,
    "hooks": strategies.child_wins,
    "hooks_inheritance": strategies.child_or_parent,
    "iam_role": strategies.child_wins,
    "sceptre_role": strategies.child_wins,
    "iam_role_session_duration": strategies.child_wins,
    "sceptre_role_session_duration": strategies.child_wins,
    "notifications": strategies.child_wins,
    "notifications_inheritance": strategies.child_or_parent,
    "on_failure": strategies.child_wins,
    "parameters": strategies.child_wins,
    "parameters_inheritance": strategies.child_or_parent,
    "profile": strategies.child_wins,
    "project_code": strategies.child_wins,
    "protect": strategies.child_wins,
    "region": strategies.child_wins,
    "required_version": strategies.child_wins,
    "role_arn": strategies.child_wins,
    "cloudformation_service_role": strategies.child_wins,
    "sceptre_user_data": strategies.child_wins,
    "sceptre_user_data_inheritance": strategies.child_or_parent,
    "stack_name": strategies.child_wins,
    "stack_tags": strategies.child_wins,
    "stack_tags_inheritance": strategies.child_or_parent,
    "stack_timeout": strategies.child_wins,
    "template_bucket_name": strategies.child_wins,
    "template_key_value": strategies.child_wins,
    "template": strategies.child_wins,
    "template_path": strategies.child_wins,
    "ignore": strategies.child_wins,
    "obsolete": strategies.child_wins,
}


STACK_GROUP_CONFIG_ATTRIBUTES = ConfigAttributes(
    {"project_code", "region"},
    {
        "template_bucket_name",
        "template_key_prefix",
        "required_version",
        "j2_environment",
    },
)

STACK_CONFIG_ATTRIBUTES = ConfigAttributes(
    {},
    {
        "template_path",
        "template",
        "dependencies",
        "dependencies_inheritance",
        "hooks",
        "hooks_inheritance",
        "iam_role",
        "sceptre_role",
        "iam_role_session_duration",
        "sceptre_role_session_duration",
        "notifications",
        "on_failure",
        "parameters",
        "parameters_inheritance",
        "profile",
        "protect",
        "role_arn",
        "cloudformation_service_role",
        "sceptre_user_data",
        "sceptre_user_data_inheritance",
        "stack_name",
        "stack_tags",
        "stack_tags_inheritance",
        "stack_timeout",
    },
)

REQUIRED_KEYS = STACK_GROUP_CONFIG_ATTRIBUTES.required.union(
    STACK_CONFIG_ATTRIBUTES.required
)


class ConfigReader(object):
    """
    Parses YAML configuration files and produces Stack objects.

    Responsible for loading Resolvers and Hook classes and adding them as
    constructors to the PyYAML parser.

    :param context: A SceptreContext.
    :type sceptre.context.SceptreContext:
    """

    def __init__(self, context):
        self.logger = logging.getLogger(__name__)
        self.context = context
        self.full_config_path = self.context.full_config_path()

        # Check is valid sceptre project folder
        self._check_valid_project_path(self.full_config_path)

        # Add Resolver and Hook classes to PyYAML loader
        self._add_yaml_constructors(["sceptre.hooks", "sceptre.resolvers"])
        if not self.context.user_variables:
            self.context.user_variables = {}

        self.templating_vars = {"var": self.context.user_variables}

    @staticmethod
    def _iterate_entry_points(group):
        """
        Helper to determine whether to use pkg_resources or importlib.metadata.
        https://docs.python.org/3/library/importlib.metadata.html
        """
        pass

    def _add_yaml_constructors(self, entry_point_groups):
        """
        Adds PyYAML constructor functions for all classes found registered at
        the given entry point groups. Classes are registered whereby the node
        tag is the entry point name.

        :param entry_point_groups: Names of entry point groups.
        :type entry_point_groups: list
        """
        pass

    def resolve_node_tag(self, loader, node):
        pass

    def construct_stacks(self) -> Tuple[Set[Stack], Set[Stack]]:
        """
        Traverses the files under the command path.
        For each file encountered, a Stack is constructed
        using the correct config. Dependencies are traversed
        and a final set of Stacks is returned.

        :returns: A set of Stacks.
        """
        pass

    def resolve_stacks(self, stack_map) -> Set[Stack]:
        """
        Transforms map of Stacks into a set of Stacks, transforms dependencies
        from a list of Strings (stack names) to a list of Stacks.

        :param stack_map: Map of stacks, containing dependencies as list of Strings.
        :type base_config: dict
        :returns: Set of stacks, containing dependencies as list of Stacks.
        :rtype: set
        :raises: sceptre.exceptions.DependencyDoesNotExistError
        """
        pass

    def _read(self, rel_path, base_config=None):
        """
        Reads in configuration from one or more YAML files
        within the Sceptre project folder.

        :param rel_path: Relative path to config to read.
        :type rel_path: str
        :param base_config: Base config to provide defaults.
        :type base_config: dict
        :returns: Config read from config files.
        :rtype: dict
        """
        pass

    def _recursive_read(
        self, directory_path: str, filename: str, stack_group_config: dict
    ) -> dict:
        """
        Traverses the directory_path, from top to bottom, reading in all
        relevant config files. If config attributes are encountered further
        down the StackGroup they are merged with the parent as defined in the
        `CONFIG_MERGE_STRATEGIES` dict.

        :param directory_path: Relative directory path to config to read.
        :param filename: File name for the config to read.
        :param stack_group_config: The loaded config file for the StackGroup
        :returns: Representation of inherited config.
        """
        pass

    def _get_merge_with_stratgies(self, left: dict, right: dict) -> dict:
        """
        Returns a new dict with only the merge values of the two inputs, using the
        merge strategies defined for each key.
        """
        pass

    def _render(self, directory_path, basename, stack_group_config):
        """
        Reads a configuration file, loads the config file as a template
        and returns config loaded from the file.

        :param directory_path: Relative directory path to config to read.
        :type directory_path: str
        :param basename: The filename of the config file
        :type basename: str
        :param stack_group_config: The loaded config file for the StackGroup
        :type stack_group_config: dict
        :returns: rendered template of config file.
        :rtype: dict
        """
        pass

    @staticmethod
    def _check_valid_project_path(config_path):
        """
        Raises an InvalidSceptreDirectoryError if ``path`` is not a directory.

        :param path: A config directory path.
        :type path: str
        :raises: sceptre.exceptions.InvalidSceptreDirectoryError
        """
        pass

    def _check_version(self, config):
        """
        Raises a VersionIncompatibleException when the current Sceptre version
        does not comply with the configured version requirement.

        :raises: sceptre.exceptions.VersionIncompatibleException
        """
        pass

    @staticmethod
    def _collect_s3_details(stack_name, config):
        """
        Collects and constructs details for where to store the Template in S3.

        :param stack_name: Stack name.
        :type stack_name: str
        :param config: Config with details.
        :type config: dict
        :returns: S3 details.
        :rtype: dict
        """
        pass

    def _construct_stack(self, rel_path, stack_group_config=None):
        """
        Constructs an individual Stack object from a config path and a
        base config.

        :param rel_path: A relative config file path.
        :type rel_path: str
        :param stack_group_config: The Stack group config to use as defaults.
        :type stack_group_config: dict
        :returns: Stack object
        :rtype: sceptre.stack.Stack
        """
        pass

    def _parsed_stack_group_config(self, stack_group_config):
        """
        Remove all config items that are supported by Sceptre and
        remove the `project_path` and `stack_group_path` added by `read()`.
        Return a dictionary that has only user-specified config items.
        """
        pass
